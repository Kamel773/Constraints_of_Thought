import cadquery as cq

main_length = 1.05974
main_width = 0.362338
main_height = main_width
main = cq.Workplane('XY').box(main_length, main_width, main_height)

pocket_length = 0.954546
pocket_width = 0.261039
pocket_depth = 0.314632
pocket = (
    cq.Workplane('XY')
    .center(0,0)
    .workplane(offset=(main_height/2 - pocket_depth/2))
    .rect(pocket_length, pocket_width)
    .extrude(-pocket_depth)
)
main = main.cut(pocket)

leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632
leg_offset_y = 0  # Centered front-to-back
leg_offset_x = (main_length/2) - (leg_length/2)
leg_z = -(main_height/2) - (leg_height/2)

left_leg = (
    cq.Workplane('XY')
    .transformed(offset=(-leg_offset_x, leg_offset_y, leg_z))
    .box(leg_length, leg_width, leg_height)
)

right_leg = (
    cq.Workplane('XY')
    .transformed(offset=(leg_offset_x, leg_offset_y, leg_z))
    .box(leg_length, leg_width, leg_height)
)

main = main.union(left_leg).union(right_leg)

rod_diameter = 0.108522
rod_radius = rod_diameter / 2
# Distance between inner faces of legs (leg outer surfaces are at +/-leg_offset_x)
rod_length = 2 * leg_offset_x
rod_z = leg_z - (leg_height/2) + (rod_diameter/2)

rod = (
    cq.Workplane('XY')
    .workplane(offset=rod_z)
    .center(0, 0)
    .transformed(rotate=(0,90,0))
    .cylinder(height=rod_length, radius=rod_radius, centered=True)
)

result = main.union(rod)

result.val().exportStl('MCTS_with_Const.stl')
