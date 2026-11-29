import cadquery as cq
base_diameter = 0.15
base_radius = base_diameter / 2
base_height = 0.0375
stem_length = 0.691425
stem_width = 0.093715
stem_height = 0.02625
cyl = cq.Workplane("XY").circle(base_radius).extrude(base_height)
stem_center_y = base_radius + (stem_width / 2)
stem = (
    cq.Workplane("XY")
    .center(0, stem_center_y)
    .workplane(offset=base_height)
    .rect(stem_length, stem_width)
    .extrude(stem_height)
)
result = cyl.union(stem)
result = result.rotate((0,0,0), (1,0,0), -90)
result.val().exportStl("MCTS_with_Const.stl")