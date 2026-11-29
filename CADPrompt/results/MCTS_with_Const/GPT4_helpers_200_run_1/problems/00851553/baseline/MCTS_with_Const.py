import cadquery as cq
# Dimensions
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
# Hollow cut (centered on top face)
cut_x = 0
cut_y = 0
cut_z = (main_depth - cut_depth)/2  # top face to depth
result = result.faces("+Z").workplane(centerOption="CenterOfMass").center(cut_x, cut_y).rect(cut_length, cut_width).cutBlind(-cut_depth)
# Leg Y positions (centered on width)
leg_y = 0
# Leg X positions
leg_offset_x = (main_length/2) - (leg_length/2)
leg_z = -(main_depth/2) - (leg_height/2)
# Left leg
result = result.union(
    cq.Workplane("XY").center(-leg_offset_x, leg_y).workplane(offset=leg_z).box(leg_length, leg_width, leg_height)
)
# Right leg
result = result.union(
    cq.Workplane("XY").center(leg_offset_x, leg_y).workplane(offset=leg_z).box(leg_length, leg_width, leg_height)
)
# Rod (between legs)
rod_length = main_length - leg_length  # inside face to inside face
rod_z = -(main_depth/2) - leg_height + (rod_diameter/2) + 0.01  # slightly above bottom of legs
rod_y = 0
rod_start_x = - (rod_length/2)
result = result.union(
    cq.Workplane("XY").center(0, rod_y).workplane(offset=rod_z).cylinder(rod_length, rod_diameter/2, centered=(True, False, True)).rotate((0,0,0),(0,1,0),90)
)
result.val().exportStl("MCTS_with_Const.stl")