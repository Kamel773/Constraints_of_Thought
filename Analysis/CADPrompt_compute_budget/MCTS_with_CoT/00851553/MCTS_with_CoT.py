import cadquery as cq

length = 1.05974
width = 0.362338
depth = width
hollow_length = 0.954546
hollow_width = 0.261039
hollow_depth = 0.314632
leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632
rod_diameter = 0.108522
rod_length = length - 2 * (leg_length / 2)

result = (
    cq.Workplane("XY")
    .box(length, width, depth, centered=(True, True, False))
)

result = (
    result.faces("+Z").workplane()
    .center(0, 0)
    .rect(hollow_length, hollow_width)
    .cutBlind(-hollow_depth)
)

leg_y = 0
left_leg_x = - (length / 2) + (leg_length / 2)
right_leg_x = (length / 2) - (leg_length / 2)
leg_z = -depth

left_leg = (
    cq.Workplane("XY")
    .transformed(offset=(left_leg_x, leg_y, leg_z))
    .box(leg_length, leg_width, leg_height, centered=(True, True, False))
)
result = result.union(left_leg)

right_leg = (
    cq.Workplane("XY")
    .transformed(offset=(right_leg_x, leg_y, leg_z))
    .box(leg_length, leg_width, leg_height, centered=(True, True, False))
)
result = result.union(right_leg)

rod_z = -depth - leg_height + (rod_diameter / 2)
rod_start = (left_leg_x, leg_y, rod_z)
rod_end = (right_leg_x, leg_y, rod_z)

rod_path = cq.Workplane("XY").workplane(offset=rod_z).moveTo(left_leg_x, leg_y).lineTo(right_leg_x, leg_y).wire()
rod_profile = cq.Workplane("XY").workplane(offset=rod_z).center(left_leg_x, leg_y).circle(rod_diameter/2)
rod = rod_profile.sweep(rod_path)

result = result.union(rod)

result.val().exportStl("MCTS_with_CoT.stl")