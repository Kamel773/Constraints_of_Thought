import cadquery as cq
base_width = 0.440093
base_height = 0.143395
base_thickness = 0.143395
outer_wall_width = base_width
outer_wall_height = base_height
inner_wall_width = 0.382387
inner_wall_height = 0.721321
wall_thickness_x = (outer_wall_width - inner_wall_width) / 2
wall_thickness_y = (outer_wall_height - inner_wall_height) / 2
wall_height = 0.131228
fillet_radius = 0.017381
trans_x = (outer_wall_width / 2) - 0.030417
trans_y = (outer_wall_height / 2) - 0.030417 + 0.001564
trans_z = (base_thickness + wall_height) / 2
result = (
    cq.Workplane("XY")
    .rect(base_width, base_height)
    .extrude(base_thickness)
)
walls = (
    cq.Workplane("XY")
    .rect(outer_wall_width, outer_wall_height)
    .rect(inner_wall_width, inner_wall_height)
    .extrude(wall_height)
    .translate((0, 0, base_thickness))
)
inner_x = inner_wall_width / 2
inner_y = inner_wall_height / 2
def is_near(val, ref):
    return abs(val - ref) < 1e-6
inner_edges = walls.edges("|Z").filter(lambda e: (
    is_near(abs(e.Center().x), inner_x) and is_near(abs(e.Center().y), inner_y)
))
walls = inner_edges.fillet(fillet_radius)
result = result.union(walls)
result = result.translate((trans_x, trans_y, trans_z))
result.val().exportStl("MCTS_with_Const.stl")