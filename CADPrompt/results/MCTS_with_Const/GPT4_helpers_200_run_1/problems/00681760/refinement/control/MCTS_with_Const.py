import cadquery as cq

length = 0.525
width = 0.75
rect_height = 0.1125
trap_long_base = length
trap_short_base = 0.3
trap_height = rect_height

base = cq.Workplane('XY').box(length, width, rect_height)

rect_x_edge = length / 2

trap_profile = [
    (rect_x_edge - trap_short_base/2, rect_height),
    (rect_x_edge + trap_short_base/2, rect_height),
    (rect_x_edge + trap_long_base/2, rect_height + trap_height),
    (rect_x_edge - trap_long_base/2, rect_height + trap_height)
]

trapezium = (
    cq.Workplane('XY')
    .moveTo(trap_profile[0][0], trap_profile[0][1])
    .lineTo(trap_profile[1][0], trap_profile[1][1])
    .lineTo(trap_profile[2][0], trap_profile[2][1])
    .lineTo(trap_profile[3][0], trap_profile[3][1])
    .close()
    .extrude(width)
)

result = base.union(trapezium)

result.val().exportStl("MCTS_with_Const.stl")
