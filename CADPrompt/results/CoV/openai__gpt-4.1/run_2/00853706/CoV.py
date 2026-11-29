import math
import cadquery as cq

result = (
    cq.Workplane('XY')
    .polygon(6, 1.15342 / math.sin(math.pi / 6))
    .extrude(0.249723)
    .faces('>Z').workplane()
    .transformed(rotate=(0, 0, 10))
    .polygon(6, 0.865066 / math.sin(math.pi / 6))
    .extrude(0.199778)
    .faces('>Z').workplane()
    .transformed(rotate=(0, 0, 22))
    .polygon(6, 0.576711 / math.sin(math.pi / 6))
    .extrude(0.099889)
    .faces('>Z').workplane()
    .transformed(rotate=(0, 0, 37))
    .polygon(3, 2 * 0.228054)
    .extrude(0.079911)
)

result.val().exportStl('CoV.stl')