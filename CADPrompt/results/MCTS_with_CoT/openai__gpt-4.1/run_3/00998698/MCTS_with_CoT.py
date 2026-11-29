import cadquery as cq
import math
rect_length = 0.5
rect_width = 0.433013
oct_cut = 0.125
surf_thick = 0.125
hex_diameter = 0.5
hex_radius = hex_diameter / 2
leg_height = 0.75
wp = cq.Workplane("XY").rect(rect_length, rect_width).extrude(surf_thick)
for xsign, ysign in [(1,1),(-1,1),(-1,-1),(1,-1)]:
    x0 = xsign * rect_length/2
    y0 = ysign * rect_width/2
    pts = [
        (x0, y0),
        (x0 - xsign*oct_cut, y0),
        (x0, y0 - ysign*oct_cut)
    ]
    cut_wire = cq.Workplane("XY").polyline(pts+[pts[0]]).close().extrude(surf_thick)
    wp = wp.cut(cut_wire)
surf = wp
hex_centers = [(0, rect_width/2), (0, -rect_width/2)]
for center in hex_centers:
    hex_sketch = cq.Workplane("XY").center(center[0], center[1]).polygon(6, hex_diameter)
    surf = surf.union(hex_sketch.extrude(leg_height))
surf.val().exportStl("MCTS_with_CoT.stl")