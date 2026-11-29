import cadquery as cq

base_width = 0.440093
base_height = 0.143395
base_depth = 0.143395
wall_outer_width = 0.440093
wall_outer_height = 0.143395
wall_inner_width = 0.382387
wall_inner_height = 0.721321
wall_height = 0.131228
chamfer_radius = 0.017381
trans_x = (base_width / 2) - 0.030417
trans_y = (base_height / 2) - 0.030417 + 0.001564
trans_z = (base_depth + wall_height) / 2

base = (
    cq.Workplane("XY")
    .rect(base_width, base_height)
    .extrude(base_depth)
)

walls = (
    cq.Workplane("XY")
    .workplane(offset=base_depth)
    .rect(wall_outer_width, wall_outer_height)
    .extrude(wall_height)
    .faces(">Z").workplane()
    .rect(wall_inner_width, wall_inner_height)
    .cutBlind(-wall_height)
)

inner_x = wall_inner_width / 2
inner_y = wall_inner_height / 2
tol = 1e-4

def is_inner_vertical(e):
    v0 = e.startPoint().toTuple()
    v1 = e.endPoint().toTuple()
    if abs(v0[0] - v1[0]) > tol or abs(v0[1] - v1[1]) > tol:
        return False
    xs = abs(v0[0])
    ys = abs(v0[1])
    if abs(xs-inner_x) < tol and abs(ys-inner_y) < tol:
        if abs(v0[2] - v1[2]) > tol:
            return True
    return False

inner_edges = walls.edges("|Z").filter(is_inner_vertical)
if len(inner_edges.vals()) > 0:
    walls = walls.edges(inner_edges.selector).fillet(chamfer_radius)

result = base.union(walls)
result = result.translate((trans_x, trans_y, trans_z))
result.val().exportStl("MCTS_with_Const.stl")
