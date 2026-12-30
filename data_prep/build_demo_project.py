"""Build the demo project, the shared style library, and the guide figures.

    python data_prep/build_demo_project.py

Run data_prep/build_baltimore_gpkg.py first. Writes:
    data/legend_and_mask_demo.qgz   two print layouts, ready to open
    styles/ge383_styles.xml              legend patch shapes and mask fills
    guides/img/*.png                 exports of both layouts
"""
import os
import sys
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from qgis.core import *  # noqa: F401,F403
from qgis.PyQt.QtCore import QRectF, QSizeF
from qgis.PyQt.QtGui import QColor, QFont

ROOT = Path(__file__).resolve().parents[1]
GPKG = ROOT / "data" / "baltimore.gpkg"
QGZ = ROOT / "data" / "legend_and_mask_demo.qgz"
STYLES = ROOT / "styles" / "ge383_styles.xml"
IMG = ROOT / "guides" / "img"

app = QgsApplication([], False)
app.initQgis()
project = QgsProject.instance()
project.setCrs(QgsCoordinateReferenceSystem("EPSG:26985"))
project.setTitle("GES 383: the city in the legend, and the inverted polygon mask")


def load(table, name):
    layer = QgsVectorLayer(f"{GPKG}|layername={table}", name, "ogr")
    assert layer.isValid(), table
    return layer


def fill(color, outline="#404040", width="0.1", style="solid"):
    return QgsFillSymbol.createSimple(
        {"color": color, "outline_color": outline, "outline_width": width, "outline_style": style})


# 1. Choropleth: ordinary rectangles in the legend
tracts = load("tracts", "Percent Black or African American alone")
classes = [(0, 20, "#f7fbff", "0 to < 20"), (20, 40, "#c6dbef", "20 to < 40"),
           (40, 60, "#73b2d8", "40 to < 60"), (60, 80, "#2979b9", "60 to < 80"),
           (80, 100, "#1f3068", "80 to 100")]
# Class i holds values from its lower bound up to, but not including, its upper bound
ranges = [QgsRendererRange(lo, hi if hi == 100 else hi - 0.0001, fill(c), lab) for lo, hi, c, lab in classes]
tracts.setRenderer(QgsGraduatedSymbolRenderer("pct_black", ranges))

# 2. City outline: no fill, and the city's own shape in the legend
outline = load("city_legal", "Baltimore City")
outline.setRenderer(QgsSingleSymbolRenderer(fill("255,255,255,0", "#000000", "0.5")))

# 3. The mask: the same polygon again, drawn with the Inverted Polygons renderer
SHADE = "70,70,70,120"
FADE = "255,255,255,190"
mask = load("city_legal", "Mask: everything outside the city")
mask.setRenderer(QgsInvertedPolygonRenderer(QgsSingleSymbolRenderer(fill(SHADE, style="no")).clone()))

project.addMapLayers([outline, mask, tracts])  # first in the list is drawn on top
tree = project.layerTreeRoot()
order = [n.name() for n in tree.children()]
assert order == [outline.name(), mask.name(), tracts.name()], order

themes = project.mapThemeCollection()
model = QgsLayerTreeModel(tree)
for theme, visible in (("Outline only", False), ("City highlighted", True)):
    tree.findLayer(mask.id()).setItemVisibilityChecked(visible)
    themes.insert(theme, QgsMapThemeCollection.createThemeFromCurrentState(tree, model))


def patch_from(table, tolerance=100):
    geom = QgsGeometry(next(load(table, "p").getFeatures()).geometry()).simplify(tolerance)
    return QgsLegendPatchShape(Qgis.SymbolType.Fill, geom, True)


PATCHES = {"Baltimore City, legal boundary": patch_from("city_legal"),
           "Baltimore City, shoreline": patch_from("city_shoreline"),
           "Baltimore County, shoreline": patch_from("county_shoreline", 250)}

# Shared style library
style = QgsStyle()
style.createMemoryDatabase()
for name, shape in PATCHES.items():
    style.addLegendPatchShape(name, shape, True)
    style.tagSymbol(QgsStyle.StyleEntity.LegendPatchShapeEntity, name, ["GES 383"])
for name, sym in {"Mask, shade": fill(SHADE, style="no"), "Mask, fade": fill(FADE, style="no")}.items():
    style.addSymbol(name, sym, True)
    style.tagSymbol(QgsStyle.StyleEntity.SymbolEntity, name, ["GES 383"])
STYLES.parent.mkdir(exist_ok=True)
assert style.exportXml(str(STYLES))


def text_format(size, bold=False, color="#111111"):
    t = QgsTextFormat()
    font = QFont("Open Sans")
    font.setBold(bold)
    t.setFont(font)
    t.setSize(size)
    t.setSizeUnit(Qgis.RenderUnit.Points)
    t.setColor(QColor(color))
    return t


def add_label(layout, text, rect, size, bold=False, color="#111111"):
    item = QgsLayoutItemLabel(layout)
    item.setText(text)
    item.setTextFormat(text_format(size, bold, color))
    layout.addLayoutItem(item)
    item.attemptSetSceneRect(QRectF(*rect))


def make_layout(name, theme, title):
    layout = QgsPrintLayout(project)
    layout.initializeDefaults()
    layout.setName(name)
    layout.pageCollection().page(0).setPageSize(QgsLayoutSize(170, 200))
    add_label(layout, title, (8, 6, 156, 9), 14, True)

    m = QgsLayoutItemMap(layout)
    m.setId("Main map")
    layout.addLayoutItem(m)
    m.attemptSetSceneRect(QRectF(8, 17, 154, 165))
    m.setFollowVisibilityPreset(True)
    m.setFollowVisibilityPresetName(theme)
    extent = tracts.extent()
    extent.grow(1500)
    m.zoomToExtent(extent)

    lg = QgsLayoutItemLegend(layout)
    lg.setId("Legend")
    layout.addLayoutItem(lg)
    lg.setLinkedMap(m)
    lg.setSyncMode(Qgis.LegendSyncMode.Manual)
    root = lg.model().rootGroup()
    root.clear()
    node = root.addLayer(tracts)
    node.setCustomProperty("legend/title-label", "Percent Black or\nAfrican American alone")
    city = root.addLayer(outline)
    city.setPatchShape(PATCHES["Baltimore City, legal boundary"])
    city.setPatchSize(QSizeF(7, 7))  # same width as the rectangles, so labels align
    for part, size in ((Qgis.LegendComponent.Subgroup, 10), (Qgis.LegendComponent.SymbolLabel, 9.5)):
        s = lg.style(part)
        s.setTextFormat(text_format(size))
        lg.setStyle(part, s)
    top = lg.style(Qgis.LegendComponent.Subgroup)
    top.setMargin(QgsLegendStyle.Side.Top, 0)
    lg.setStyle(Qgis.LegendComponent.Subgroup, top)
    lg.setBackgroundEnabled(True)
    lg.setBackgroundColor(QColor("white"))
    lg.attemptMove(QgsLayoutPoint(111, 19))
    lg.adjustBoxSize()

    bar = QgsLayoutItemScaleBar(layout)
    layout.addLayoutItem(bar)
    bar.setStyle("Single Box")
    bar.setLinkedMap(m)
    bar.setUnits(Qgis.DistanceUnit.Kilometers)
    bar.setUnitLabel(" km")
    bar.setUnitsPerSegment(5)
    bar.setNumberOfSegments(2)
    bar.setNumberOfSegmentsLeft(0)
    bar.setHeight(2)
    bar.setTextFormat(text_format(8.5))
    bar.attemptMove(QgsLayoutPoint(10, 169))
    bar.update()

    add_label(layout, "Census tracts, Baltimore City and Baltimore County. Source: U.S. Census Bureau, 2020-2024 "
              "American Community Survey, table B02001. After Jurjevich and Mahmoudi (2024), Figure 1. "
              "Two county tracts with no residents are blank.",
              (8, 185, 154, 12), 7.5, color="#444444")
    project.layoutManager().addLayout(layout)
    return layout


IMG.mkdir(parents=True, exist_ok=True)
layouts = [
    (make_layout("1 Outline only", "Outline only", "The city's shape in the legend"), "legend_city_outline.png"),
    (make_layout("2 City highlighted", "City highlighted", "The city highlighted with an inverted polygon fill"), "inverted_polygon_mask.png"),
]
project.viewSettings().setDefaultViewExtent(QgsReferencedRectangle(tracts.extent(), project.crs()))
assert project.write(str(QGZ))

dpi = int(sys.argv[1]) if len(sys.argv) > 1 else 150
for layout, png in layouts:
    settings = QgsLayoutExporter.ImageExportSettings()
    settings.dpi = dpi
    result = QgsLayoutExporter(layout).exportToImage(str(IMG / png), settings)
    assert result == QgsLayoutExporter.ExportResult.Success, result
print("built with QGIS", Qgis.version())
sys.stdout.flush()
os._exit(0)
