import cadquery as cq
length = 0.058594
width = 0.75
height = 0.216797
fillet_radius = height - 0.1875
half_l = length / 2
half_w = width / 2
profile = (
    cq.Workplane("XY")
    .rect(length, width)
)
solid = profile.extrude(height)
# Select the two bottom edges along X at Y = -half_w, Z = 0 (the bottom face rectangle front edges)
def is_bottom_edge(e):
    verts = e.Vertices()
    if len(verts) != 2:
        return False
    y0 = verts[0].Y; y1 = verts[1].Y
    z0 = verts[0].Z; z1 = verts[1].Z
    on_bottom = abs(z0) < 1e-8 and abs(z1) < 1e-8
    at_front = abs(y0 + half_w) < 1e-8 and abs(y1 + half_w) < 1e-8
    return on_bottom and at_front
result = solid.edges().filter(is_bottom_edge).fillet(fillet_radius)
result.val().exportStl("MCTS_with_Const.stl")