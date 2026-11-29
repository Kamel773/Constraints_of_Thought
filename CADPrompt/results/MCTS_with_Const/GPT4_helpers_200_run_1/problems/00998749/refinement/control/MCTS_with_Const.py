import cadquery as cq
base_width = 0.440093
base_height = 0.143395
base_depth = 0.143395
wall_outer_width = 0.440093
wall_outer_height = 0.143395
wall_inner_width = 0.382387
wall_inner_height = 0.121321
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
    .rect(wall_inner_width, wall_inner_height, forConstruction=True)
    .extrude(wall_height)
)
inner_x = wall_inner_width / 2
inner_y = wall_inner_height / 2
tol = 1e-4
def is_inner_edge(e):
    v0 = e.startPoint().toTuple()
    v1 = e.endPoint().toTuple()
    if abs(v0[2] - v1[2]) < tol:
        return False
    xs0 = abs(v0[0])
    ys0 = abs(v0[1])
    xs1 = abs(v1[0])
    ys1 = abs(v1[1])
    return (
        abs(xs0-inner_x) < tol and abs(ys0-inner_y) < tol and
        abs(xs1-inner_x) < tol and abs(ys1-inner_y) < tol
    )
inner_edges = walls.edges("|Z").vals()
inner_edges_filtered = [e for e in inner_edges if is_inner_edge(e)]
if len(inner_edges_filtered) > 0:
    walls = walls.edges(inner_edges_filtered).fillet(chamfer_radius)
result = base.union(walls)
result = result.translate((trans_x, trans_y, trans_z))
result.val().exportStl("MCTS_with_Const.stl")