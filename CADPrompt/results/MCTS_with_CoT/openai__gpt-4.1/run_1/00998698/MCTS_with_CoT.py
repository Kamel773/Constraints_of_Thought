import cadquery as cq
import math

rect_w = 0.5
rect_h = 0.433013
extrude_thick = 0.125
hex_diam = 0.5
hex_extrude = 0.75
triangle_cut = 0.0625

# Create base rectangle and extrude to make a solid
base = cq.Workplane('XY').rect(rect_w, rect_h).extrude(extrude_thick)

# Cut triangles at each corner
corners = [
    (rect_w/2, rect_h/2),
    (rect_w/2, -rect_h/2),
    (-rect_w/2, -rect_h/2),
    (-rect_w/2, rect_h/2)
]

for (cx, cy) in corners:
    dx = triangle_cut if cx > 0 else -triangle_cut
    dy = triangle_cut if cy > 0 else -triangle_cut
    tri_pts = [
        (0, 0),
        (-dx, 0),
        (0, -dy)
    ]
    # Place triangle on the top face and cut
    base = base.faces('>Z').workplane(centerOption='CenterOfMass').center(cx, cy).polyline(tri_pts).close().cutBlind(-0.01)

# Add hexagons extruded from each side
hex_centers = [
    (rect_w/2, 0),
    (-rect_w/2, 0)
]
result = base
for x, y in hex_centers:
    direction = 1 if x > 0 else -1
    if direction > 0:
        hex_solid = (
            cq.Workplane('XY')
            .workplane(offset=extrude_thick)
            .center(x, y)
            .polygon(6, hex_diam)
            .extrude(hex_extrude)
        )
    else:
        hex_solid = (
            cq.Workplane('XY')
            .center(x, y)
            .polygon(6, hex_diam)
            .extrude(-hex_extrude)
        )
    result = result.union(hex_solid)

result.val().exportStl("MCTS_with_CoT.stl")