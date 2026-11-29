from cadquery import cq

cube = cq.Workplane("XY").box(0.747683, 0.747683, 0.747683)

triangle_prism = (
    cq.Workplane("XY")
    .polygon(3, 0.498375)
    .extrude(0.747683)
)

combined_shape = cube.union(triangle_prism.translate((0.124654, 0.124654, 0)))

combined_shape.val().exportStl("CoT_RS.stl")