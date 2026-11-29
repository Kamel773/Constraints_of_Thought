import cadquery as cq
main_length = 1.05974
main_width = 0.362338
main_depth = 0.362338
cut_length = 0.954546
cut_width = 0.261039
cut_depth = 0.314632
leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632
rod_diameter = 0.108522
# Main body
result = cq.Workplane("XY").box(main_length, main_width, main_depth)
# Hollow cut (centered, cut from top face down)
cut_z_offset = (main_depth / 2) - (cut_depth / 2)
result = result.faces("+Z").workplane(centerOption="CenterOfMass").rect(cut_length, cut_width).workplane(offset=-cut_depth/2).cutBlind(-cut_depth)
# Leg positions
leg_x_offset = (main_length / 2) - (leg_length / 2)
leg_y = 0
leg_z = -(main_depth / 2) - (leg_height / 2)
# Left leg
left_leg = cq.Workplane("XY").center(-leg_x_offset, leg_y).workplane(offset=leg_z).box(leg_length, leg_width, leg_height)
# Right leg
right_leg = cq.Workplane("XY").center(leg_x_offset, leg_y).workplane(offset=leg_z).box(leg_length, leg_width, leg_height)
result = result.union(left_leg).union(right_leg)
# Rod position and length (between inside faces of legs)
rod_length = main_length - leg_length
rod_z = -(main_depth / 2) - leg_height + (rod_diameter / 2) + 0.01
rod_y = 0
rod = cq.Workplane("XY").center(0, rod_y).workplane(offset=rod_z).cylinder(rod_length, rod_diameter / 2, centered=(True, False, True)).rotate((0, 0, 0), (0, 1, 0), 90)
result = result.union(rod)
result.val().exportStl("MCTS_with_Const.stl")
