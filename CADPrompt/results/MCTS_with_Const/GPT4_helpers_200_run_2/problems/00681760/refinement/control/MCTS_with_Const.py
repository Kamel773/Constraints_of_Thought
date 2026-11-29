import cadquery as cq

rect_length = 0.525
rect_width = 0.75
rect_height = 0.1125
trap_long_base = 0.525
trap_short_base = 0.3
trap_height = 0.1125

base = cq.Workplane('XY').box(rect_length, rect_width, rect_height)

trap_z0 = rect_height/2
trap_z1 = trap_z0 + trap_height

short_base_x0 = rect_length/2 - trap_short_base/2
short_base_x1 = rect_length/2 + trap_short_base/2
long_base_x0 = rect_length/2 - trap_long_base/2
long_base_x1 = rect_length/2 + trap_long_base/2

trapezium_profile = [
    (short_base_x0, trap_z0),
    (short_base_x1, trap_z0),
    (long_base_x1, trap_z1),
    (long_base_x0, trap_z1)
]

trap = (
    cq.Workplane('XZ')
    .moveTo(trapezium_profile[0][0], trapezium_profile[0][1])
    .lineTo(trapezium_profile[1][0], trapezium_profile[1][1])
    .lineTo(trapezium_profile[2][0], trapezium_profile[2][1])
    .lineTo(trapezium_profile[3][0], trapezium_profile[3][1])
    .close()
    .extrude(rect_width, both=False)
)
trap = trap.translate((0, -rect_width/2, 0))

result = base.union(trap)

result.val().exportStl("MCTS_with_Const.stl")
