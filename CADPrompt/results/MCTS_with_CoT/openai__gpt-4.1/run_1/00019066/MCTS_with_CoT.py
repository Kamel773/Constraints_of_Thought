import cadquery as cq
base_length = 0.345
base_width = 0.0024
base_thickness = 0.003
rod_width = 0.00375
rod_height = 0.75
rod_depth = 0.0075
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_thickness)
)
rod = (
    cq.Workplane("XY")
    .workplane(offset=base_thickness)
    .center(base_length/2 - rod_width/2, base_width/2 - rod_depth/2)
    .box(rod_width, rod_depth, rod_height, combine=False)
)
rod = rod.edges("|Z").fillet(0.0007)
result = base.union(rod)
result.val().exportStl("MCTS_with_CoT.stl")