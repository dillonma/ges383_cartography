"""Render the homepage pair from projected geometries with PyQGIS 4.4."""
import os
import tempfile
import shutil
from pathlib import Path
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from qgis.core import QgsApplication, QgsVectorLayer, NULL
from qgis.PyQt.QtCore import Qt, QPointF
from qgis.PyQt.QtGui import QColor, QPainter, QPen, QPainterPath, QImage

app = QgsApplication([], False)
app.initQgis()
base = Path(__file__).resolve().parents[1]
assets = base / "assets"
assets.mkdir(exist_ok=True)
tmp = tempfile.TemporaryDirectory()
source = Path(tmp.name)/"baltimore.gpkg"
shutil.copyfile(base/"data/baltimore.gpkg",source)
def layer(name):
    return QgsVectorLayer(f"{source}|layername={name}", name, "ogr")

tracts, city = layer("tracts"), layer("city_legal")
outline = next(city.getFeatures()).geometry()
assert tracts.featureCount() == 418 and city.featureCount() == 1
palette = ["#e4f2ea", "#aadcca", "#57b6ab", "#137f80", "#083e53"]

def path(geom, box, w, h, margin):
    scale = min((w-2*margin)/box.width(), (h-2*margin)/box.height())
    c = box.center()
    shape = QPainterPath()
    for poly in geom.asMultiPolygon() if geom.isMultipart() else [geom.asPolygon()]:
        for ring in poly:
            for i, pt in enumerate(ring):
                point = QPointF(w/2 + (pt.x()-c.x())*scale, h/2 - (pt.y()-c.y())*scale)
                (shape.moveTo if not i else shape.lineTo)(point)
            shape.closeSubpath()
    return shape

def stroke(painter, shape, color, width):
    pen = QPen(QColor(color))
    pen.setWidthF(width)
    pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
    painter.strokePath(shape, pen)

def render(name, masked=False, patch=False):
    w, h = (280,340) if patch else (1250,1470)
    img = QImage(w,h,QImage.Format.Format_ARGB32_Premultiplied)
    img.fill(Qt.GlobalColor.transparent)
    p = QPainter(img)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    box = outline.boundingBox() if patch else tracts.extent()
    edge = path(outline,box,w,h,18 if patch else 4)
    if not patch:
        for f in tracts.getFeatures():
            shape = path(f.geometry(),box,w,h,4)
            v = f["pct_black"]
            color = "#d4d5d9" if v == NULL else palette[min(4,int(v/20))]
            p.fillPath(shape, QColor(color))
            stroke(p,shape,"#739f9e",1.55)
        if masked:
            outside = QPainterPath()
            outside.addRect(0,0,w,h)
            outside.addPath(edge)  # odd-even fill, with the city as a hole
            p.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceAtop)
            p.fillPath(outside, QColor(98,103,106,155))
            p.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceOver)
        stroke(p,edge,"white",11)
    stroke(p,edge,"#b6441c",20 if patch else 7)
    p.end()
    assert img.save(str(assets / (name+".png")))

render("region")
render("focus",masked=True)
render("city",patch=True)
