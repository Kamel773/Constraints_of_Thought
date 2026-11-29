import cadquery as cq

main_length = 1.05974
main_width = 0.362338
main_height = main_width

result = cq.Workplane("XY").rect(main_length, main_width).extrude(main_height)

inner_length = 0.954546
inner_width = 0.261039
cavity_depth = 0.314632

result = result.faces("+Z").workplane(centerOption="CenterOfMass").center(0, 0).rect(inner_length, inner_width).cutBlind(-cavity_depth)

leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632

leg_y = 0
left_leg_x = -0.5 * (main_length - leg_length)
right_leg_x = 0.5 * (main_length - leg_length)
leg_z = -0.5 * main_height - 0.5 * leg_height

result = result.union(
    cq.Workplane("XY").center(left_leg_x, leg_y).transformed(offset=(0,0,leg_z)).box(leg_length, leg_width, leg_height)
)

result = result.union(
    cq.Workplane("XY").center(right_leg_x, leg_y).transformed(offset=(0,0,leg_z)).box(leg_length, leg_width, leg_height)
)

rod_diameter = 0.108522
rod_length = right_leg_x - left_leg_x
rod_z = leg_z - 0.5 * leg_height + 0.5 * rod_diameter
rod_y = 0

result = result.union(
    cq.Workplane("XY")
    .center(0, rod_y)
    .transformed(offset=(0, 0, rod_z), rotate=(0, 90, 0))
    .cylinder(height=rod_length, radius=rod_diameter/2)
)

result.val().exportStl("MCTS_with_CoT.stl")