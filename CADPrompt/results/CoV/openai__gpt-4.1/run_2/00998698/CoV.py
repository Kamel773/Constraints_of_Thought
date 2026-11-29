import cadquery as cq
import math

rect_w = 0.5
rect_h = 0.433013

# Calculate correct chamfer for regular octagon inscribed in rectangle
t = (rect_h/2)*(math.tan(math.pi/8))

# Octagon points (starting bottom left, CCW)
oct_pts = [
    (-rect_w/2 + t, -rect_h/2),
    (rect_w/2 - t, -rect_h/2),
    (rect_w/2, -rect_h/2 + t),
    (rect_w/2, rect_h/2 - t),
    (rect_w/2 - t, rect_h/2),
    (-rect_w/2 + t, rect_h/2),
    (-rect_w/2, rect_h/2 - t),
    (-rect_w/2, -rect_h/2 + t)
]

desk = cq.Workplane('XY').polyline(oct_pts).close().extrude(0.125)

hex_d = 0.5
hex_r = hex_d/2
hex_pts = [
    (math.cos(math.radians(a))*hex_r, math.sin(math.radians(a))*hex_r)
    for a in range(0, 360, 60)
]

# Distance from center to octagon flat (apothem)
apothem = (rect_h/2) / math.cos(math.pi/8)

leg1 = (
    cq.Workplane('XY')
    .workplane(offset=0.125)
    .center(0, apothem)
    .polyline(hex_pts).close().extrude(0.75)
)

leg2 = (
    cq.Workplane('XY')
    .workplane(offset=0.125)
    .center(0, -apothem)
    .polyline(hex_pts).close().extrude(0.75)
)

result = desk.union(leg1).union(leg2)

result.val().exportStl("CoV.stl")