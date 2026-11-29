import cadquery as cq
import math

outer_dia = 1.5
inner_dia = outer_dia - 0.342858
height = 0.010714
hole_dia = 0.105429
ring_thickness = (outer_dia - inner_dia) / 2
hole_radius = outer_dia / 2 - ring_thickness / 2
angles = [0, 120, 240]

result = cq.Workplane('XY').circle(outer_dia / 2).circle(inner_dia / 2).extrude(height)
for ang in angles:
    x = hole_radius * math.cos(math.radians(ang))
    y = hole_radius * math.sin(math.radians(ang))
    result = result.faces('>Z').workplane().center(x, y).hole(hole_dia)

result.val().exportStl('CoV.stl')