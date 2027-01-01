"""Build the Quarto site from the same Markdown students read on GitHub."""
from html import unescape
from html.parser import HTMLParser
import json
from pathlib import Path
import posixpath
import re
import shutil
import subprocess
import tempfile
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    'README.md':'', 'SYLLABUS.md':'syllabus', 'SCHEDULE.md':'schedule',
    'READINGS.md':'readings', 'guides/reading_maps.md':'guides/reading',
    'guides/first_map.md':'first-map',
    'labs/README.md':'labs', 'midterm/README.md':'midterm', 'final_project_spec.md':'project',
    'course_outline.md':'comparison', 'data/README.md':'data',
    'guides/city_in_the_legend.md':'guides/legend',
    'guides/inverted_polygon_fill.md':'guides/mask', 'web_template/README.md':'web',
}
for n in range(1,7):
    slug = f'lab{n:02}'
    [brief] = (ROOT/'labs').glob(slug+'_*.md')
    PAGES['labs/'+brief.name] = 'labs/'+slug
IMAGES = ['guides/img/'+n+'.png' for n in ['legend_city_outline','inverted_polygon_mask']]
IMAGES += ['assets/georgia-counties.jpg','assets/city-rural.jpg']
FONTS = ['assets/source-sans-pro-'+f for f in ['regular.woff','semibold.woff','license.txt']]
WEB = ['web_template/'+f for f in ['index.html','tracts.geojson','city_legal.geojson']]
KIT = ['data/baltimore.gpkg','data/legend_and_mask_demo.qgz','data/maryland.gpkg',
       'styles/ge383_styles.xml','LICENSE']
ALIASES = {'data':'data/README.md','web_template':'web_template/README.md',
           'data/FALLBACKS.txt':'downloads/FALLBACKS.txt',
           'LICENSE':'downloads/license.txt','data/maryland.gpkg':'downloads/maryland.gpkg',
           'styles/ge383_styles.xml':'downloads/ge383_styles.xml','web_template/index.html':'map/index.html'}

def cp(src, dst):
    dst.parent.mkdir(exist_ok=True,parents=True)
    shutil.copyfile(src,dst)

def pack(path, files, web=False):
    intro = ('Extract this ZIP first. Keep all subfolders together.\n'
             'For the web map, start a terminal in the folder containing index.html.\n'
             'Run python -m http.server 8000 --bind 127.0.0.1 and open http://127.0.0.1:8000/.\n'
             'MapLibre loads from the internet. The GeoJSON is local.\n')
    if not web:
        intro += ('Open data/legend_and_mask_demo.qgz in QGIS 4.4.0. Keep it beside baltimore.gpkg.\n'
                  'Use data/maryland.gpkg for Labs 2 to 4 and web_template for the web map.\n')
    with ZipFile(path,'w') as archive:
        def add(name, data):
            info = ZipInfo(name, (2026,12,31,0,0,0))
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compress_type=ZIP_DEFLATED)
        for src in files:
            add(Path(src).name if web else src, (ROOT/src).read_bytes())
        add('START.txt', intro)
        credits = (ROOT/'data/README.md').read_text().split('## `baltimore.gpkg`')[1].split('## Rebuild')[0]
        add('CREDITS.md', '# Sources for the Baltimore data\n'+credits)
    with ZipFile(path) as check:
        assert check.testzip() is None and len(check.namelist())==len(files)+2

def stage_page(src, dest, stage):
    title, body=(ROOT/src).read_text().split('\n',1)
    title=title.removeprefix('# ').replace('GES 383: Class schedule and readings','Schedule and readings')
    if dest=='syllabus': title='Syllabus: Statistical and Thematic Cartography'
    if dest=='data': title='Data and field guide'
    if dest=='data':
        for file in ['baltimore.gpkg','maryland.gpkg','legend_and_mask_demo.qgz']:
            heading='## `'+file+'`'
            body=body.replace(heading,heading+' {#'+file.replace('.','')+'}')
    if dest=='schedule':
        body=re.sub(r'(?m)([^\n])\n- ',r'\1\n\n- ',body)
    if dest=='labs':
        body=body.replace('## What to bring', '[Download the studio kit](../downloads/ges383-studio.zip) · [Data and QGIS guides](../data/README.md) · [Web starter](../web_template/README.md)\n\n## What to bring')
    if dest=='comparison':
        body=body.replace('## Check the argument','[Try the mask on the web](web_template/index.html) and inspect a tract on either side of the line.\n\n## Check the argument')
    def rewrite(m):
        url=m[1]
        if url.startswith(('#','mailto:', 'https:', 'http:')): return m[0]
        base, sep, frag = url.partition('#')
        key = posixpath.normpath(posixpath.join(posixpath.dirname(src),base))
        key=ALIASES.get(key,key)
        if key in PAGES: target=posixpath.join(PAGES[key],'index.qmd')
        elif key.startswith('data_prep/'): target='downloads/'+Path(key).name+'.txt'
        else: target=key
        return ']('+posixpath.relpath(target,dest)+sep+frag+')'
    body=re.sub(r'\]\(([^)\n]+)\)', rewrite,body)
    # Quarto treats Markdown descriptions as captions. Give each image an
    # accessible name in addition to the longer visible description.
    for name,alt in {
        'georgia-counties.jpg':'Du Bois: Black population counts by Georgia county in 1870 and 1880.',
        'city-rural.jpg':'Du Bois: the red country and villages segment coils beneath three shorter urban segments.',
        'legend_city_outline.png':'Baltimore City and County tract map with an outline-shaped boundary key.',
        'inverted_polygon_mask.png':'Baltimore tract map shaded outside the city boundary.'
    }.items():
        body=body.replace(name+')',name+'){fig-alt="'+alt+'"}')
    head = '---\ntitle: '+json.dumps(title)+'\n'+('toc-depth: 3\n' if dest=='schedule' else '')+'---\n'
    page=stage/dest/'index.qmd'
    page.parent.mkdir(exist_ok=True,parents=True)
    page.write_text(head+body)

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.anchors=set()
        self.urls=[]
        self.headings=0
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=='h1': self.headings+=1
        if 'id' in a: self.anchors.add(a['id'])
        if tag in ('a','img','script','link','source'):
            self.urls.append(a.get('href') or a.get('src') or '')

def finish_html(html):
    def table(m):
        headings=[re.sub('<[^>]*>','',h).strip() for h in re.findall('<th[ >].*?</th>',m[0],re.S)]
        if len(headings)<3:return m[0]
        def row(r):
            it=iter(headings)
            return re.sub('<td(?=[ >])',lambda _: '<td data-heading="'+next(it,'').replace('"','&quot;')+'"',r[0])
        return re.sub('<tr[ >].*?</tr>',row,m[0],flags=re.S)
    html=re.sub('<table[ >].*?</table>',table,html,flags=re.S)
    def external(a):
        s=a[0]
        if 'target=' not in s: s=s[:-1]+' target="_blank">'
        return re.sub(' rel="[^"]*"','',s)[:-1]+' rel="noopener noreferrer">'
    html=re.sub('<a [^>]*href="https?://[^>]+>',external,html)
    return re.sub(r'(?m)[ \t]+$', '', html)

def verify(out):
    pages={}
    for path in out.rglob('*.html'):
        raw=path.read_text()
        if path.parent.name!='map':
            raw=finish_html(raw)
            path.write_text(raw)
        parser=Links()
        parser.feed(raw)
        assert parser.headings==1, (path,parser.headings)
        pages[path]=parser
    errors=[]
    for path, page in pages.items():
        for url in page.urls:
            u=urlsplit(unescape(url))
            if not url or u.scheme or u.netloc: continue
            file=(path.parent/unquote(u.path)).resolve() if u.path else path
            if file.is_dir():file=file/'index.html'
            if not file.is_relative_to(out) or not file.is_file() or (
                u.fragment and file in pages and unquote(u.fragment) not in pages[file].anchors):
                errors.append((str(path.relative_to(out)),url))
    assert not errors,errors
    assert len(pages)==len(PAGES)+2, list(pages)
    assert (out/'search.json').is_file()
    print(len(pages),'pages;',sum(len(p.urls) for p in pages.values()),'references inspected.')

def build(stage):
    for item in ['_quarto.yml','_variables.yml','index.qmd','resources/index.qmd',
                 'styles.css','base.css','assets/city.png','assets/region.png','assets/focus.png',*IMAGES,*FONTS]:
        cp(ROOT/item,stage/item)
    questions=(ROOT/'README.md').read_text().split('## Four questions for every map')[1].split('## Software')[0]
    (stage/'_questions.md').write_text(questions.strip()+'\n')
    d=stage/'downloads'
    d.mkdir()
    pack(d/'ges383-studio.zip',KIT+WEB)
    pack(d/'ges383-web.zip',WEB+['LICENSE'],True)
    park='ges383-patapsco.zip'
    with ZipFile(ROOT/'downloads'/park) as z:
        assert z.testzip() is None
        assert sorted(z.namelist())==['READ_ME.txt','check_50m.tif','crossings.geojson','patapsco_10m.tif','river.geojson']
        assert z.read('READ_ME.txt')==(ROOT/'midterm/READ_ME.txt').read_bytes()
    cp(ROOT/'downloads'/park,d/park)
    first='ges383-first-map.zip'
    with ZipFile(ROOT/'downloads'/first) as z:
        assert z.testzip() is None and z.read('FIRST_MAP.md')==(ROOT/'guides/first_map.md').read_bytes()
        assert set(z.namelist())=={'START.txt','FIRST_MAP.md','streets.geojson','buildings.geojson',
                                   'parks.geojson','crossings.geojson','benches.geojson','bus_stops.geojson'}
        assert b'ODbL' in z.read('START.txt')
    cp(ROOT/'downloads'/first,d/first)
    for kit,notes in [('ges383-fallbacks.zip','data/FALLBACKS.txt'),
                      ('ges383-offline-web.zip','web_template/OFFLINE.txt')]:
        with ZipFile(ROOT/'downloads'/kit) as z:
            assert z.testzip() is None and z.read('START.txt')==(ROOT/notes).read_bytes()
        cp(ROOT/'downloads'/kit,d/kit)
    for item in ['styles/ge383_styles.xml','data/maryland.gpkg','LICENSE','data_prep/build_maryland_gpkg.py',
                 'data_prep/build_patapsco.py','data/FALLBACKS.txt','data_prep/build_fallbacks.py',
                 'data_prep/build_first_map.py']:
        cp(ROOT/item,d/('license.txt' if item=='LICENSE' else Path(item).name+('.txt' if item.endswith('.py') else '')))
    for src,dest in PAGES.items():
        if dest:stage_page(src,dest,stage)
    subprocess.run(['quarto','render','--quiet'],cwd=stage,check=True)
    out=stage/'docs'
    for css in (out/'site_libs/bootstrap').glob('bootstrap-*.min.css'):
        # Cosmo requests a web font by default. Ship the OFL faces locally.
        css.write_text(re.sub(r'@import\s*"https://fonts\.googleapis\.com/[^"]+";', '', css.read_text()))
    assert all((out/f).is_file() for f in FONTS)
    cp(ROOT/'midterm/READ_ME.txt',out/'midterm/READ_ME.txt')
    for item in WEB: cp(ROOT/item,out/'map'/Path(item).name)
    # Keep explicit index files on hosts without directory-index support.
    nav=out/'site_libs/quarto-nav/quarto-nav.js'
    clean=r'links[i].href = links[i].href.replace(/\/index\.html/, "/");'
    if clean in nav.read_text():
        nav.write_text(nav.read_text().replace(clean,'// Keep the explicit index.html path.'))
    # Reader preferences, tab sets and announcement state are page-local.
    # Do not retain a student's preferences on a shared workstation.
    for js in [nav,out/'site_libs/quarto-html/quarto.js',out/'site_libs/quarto-html/tabsets/tabsets.js']:
        code=js.read_text()
        if 'localStorage' in code:
            adapter=('const coursePrefs = {values:new Map(),getItem(k){return this.values.get(k) ?? null;},'
                     'setItem(k,v){this.values.set(k,String(v));}};\n')
            js.write_text(adapter+re.sub(r'(?:window\.)?localStorage\b','coursePrefs',code))
    demo=out/'map/index.html'
    demo.write_text(demo.read_text().replace('<section id="panel">',
        '<section id="panel"><a href="../resources/index.html" class="return">GES 383 · Data and guides</a>'))
    (out/'.nojekyll').touch()
    verify(out)
    for item in ['ges383-studio.zip','ges383-web.zip']: cp(d/item,ROOT/'downloads'/item)
    if (ROOT/'docs').exists():shutil.rmtree(ROOT/'docs')
    shutil.copytree(out,ROOT/'docs')

if __name__=='__main__':
    with tempfile.TemporaryDirectory(prefix='ges383-') as tmp:build(Path(tmp).resolve())
