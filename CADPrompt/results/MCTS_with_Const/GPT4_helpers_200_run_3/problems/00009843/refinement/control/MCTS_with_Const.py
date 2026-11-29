import cadquery as cq
base_length = 1.40217
base_width = 0.062517
base_height = 0.75
second_length = 1.27174
second_width = 0.103421
second_height = 0.75
trap_base = 1.33696
trap_top = 1.29696
trap_height = 0.75
trap_depth = 0.12
result = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_height)
)
second_z_offset = (base_height + second_height) / 2
result = (
    result.union(
        cq.Workplane("XY")
        .transformed(offset=(0, 0, second_z_offset))
        .box(second_length, second_width, second_height)
    )
)
trap_z_offset = base_height + second_height + trap_height / 2
trap_points = [
    (-trap_base / 2, -trap_depth / 2),
    (trap_base / 2, -trap_depth / 2),
    (trap_top / 2, trap_depth / 2),
    (-trap_top / 2, trap_depth / 2)
]
result = (
    result.union(
        cq.Workplane("XY")
        .transformed(offset=(0, 0, trap_z_offset))
        .polyline(trap_points)
        .close()
        .extrude(trap_height)
    )
)
result.val().exportStl("MCTS_with_Const.stl")