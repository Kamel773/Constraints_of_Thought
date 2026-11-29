import cadquery as cq

base_width = 0.440093
base_height = 0.143395
base_thickness = 0.143395
wall_outer_width = base_width
wall_outer_height = base_height
wall_inner_width = 0.382387
wall_inner_height = 0.721321
wall_height = 0.131228
fillet_radius = 0.017381

trans_x = (base_width / 2) - 0.030417
trans_y = (base_height / 2) - 0.030417 + 0.001564
trans_z = (base_thickness + wall_height) / 2

base = (
    cq.Workplane("XY")
    .rect(base_width, base_height)
    .extrude(base_thickness)
)

walls_sketch = (
    cq.Workplane("XY")
    .rect(wall_outer_width, wall_outer_height)
    .rect(wall_inner_width, wall_inner_height)
    .extrude(wall_height)
)

walls = walls_sketch.translate((0, 0, base_thickness))

inner_x = wall_inner_width / 2
inner_y = wall_inner_height / 2
def is_near(val, ref):
    return abs(val - ref) < 1e-6
inner_edges = walls.edges("|Z").filter(
    lambda e: (
        is_near(abs(e.Center().x), inner_x) and is_near(abs(e.Center().y), inner_y)
    )
)
walls = inner_edges.fillet(fillet_radius)

result = base.union(walls)

result = result.translate((trans_x, trans_y, trans_z))

result.val().exportStl("MCTS_with_Const.stl")