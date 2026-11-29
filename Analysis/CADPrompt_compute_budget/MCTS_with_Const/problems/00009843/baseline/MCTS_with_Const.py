import cadquery as cq
base_length = 1.40217
base_width = 0.062517
base_height = 0.75
base = cq.Workplane('XY').box(base_length, base_width, base_height)
second_length = 1.27174
second_width = 0.103421
second_height = 0.75
second_offset_x = (base_length - second_length) / 2
second_offset_y = (base_width - second_width) / 2
second = (
    base.faces('>Z')
        .workplane(centerOption='CenterOfMass')
        .center(second_offset_x, second_offset_y)
        .box(second_length, second_width, second_height, combine=False)
)
trap_base = 1.33696
trap_top = trap_base - 0.08
trap_height = 0.75
trap_depth = 0.13
trap_offset_x = 0
trap_offset_y = 0
trap_profile = (
    cq.Workplane('XY')
    .polyline([
        (-trap_base/2, 0),
        (trap_base/2, 0),
        (trap_top/2, trap_height),
        (-trap_top/2, trap_height)
    ])
    .close()
)
trap = (
    trap_profile.extrude(trap_depth, both=True, combine=False)
)
y_adjust = 0
z_offset = base_height + second_height
trap_final = (
    trap.translate((0, y_adjust, z_offset))
)
result = base.union(second).union(trap_final)
result.val().exportStl("MCTS_with_Const.stl")