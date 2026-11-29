import cadquery as cq
# Corrections per verification feedback:
# - The main body (top part) must be extruded to the full width (0.362338 units), not to the cutout depth.
# - The rod must have a length equal to the distance between the outer faces of the legs, not the rod diameter.

# Dimensions
main_length = 1.05974
main_width = 0.362338
main_depth = main_width  # Top part depth = width
cut_length = 0.954546
cut_width = 0.261039
cut_depth = 0.314632
leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632
rod_diameter = 0.108522

# Main body (top part)
result = cq.Workplane("XY").box(main_length, main_width, main_depth)

# Hollow cutout (centered on top face, cut downwards)
cut_x = 0
cut_y = 0
cut_z = (main_depth - cut_depth) / 2  # position of top face to depth
result = result.faces("+Z").workplane(centerOption="CenterOfMass").center(cut_x, cut_y).rect(cut_length, cut_width).cutBlind(-cut_depth)

# Leg positions
leg_y = 0  # Centered on width
leg_offset_x = (main_length / 2) - (leg_length / 2)
leg_z = -(main_depth / 2) - (leg_height / 2)

# Left leg
left_leg = cq.Workplane("XY").center(-leg_offset_x, leg_y).workplane(offset=leg_z).box(leg_length, leg_width, leg_height)
result = result.union(left_leg)

# Right leg
right_leg = cq.Workplane("XY").center(leg_offset_x, leg_y).workplane(offset=leg_z).box(leg_length, leg_width, leg_height)
result = result.union(right_leg)

# Rod (between outer faces of legs)
rod_length = main_length - 0  # Make the rod span the full leg-to-leg outer distance
rod_z = -(main_depth / 2) - leg_height + (rod_diameter / 2) + 0.01  # near the bottom of the legs
rod_y = 0
# The rod must go from left to right, so center at X=0, Y=0
rod = (
    cq.Workplane("XY")
    .center(0, rod_y)
    .workplane(offset=rod_z)
    .cylinder(rod_length, rod_diameter / 2, centered=(True, False, True))
    .rotate((0, 0, 0), (0, 1, 0), 90)
)
result = result.union(rod)

result.val().exportStl("MCTS_with_Const.stl")
