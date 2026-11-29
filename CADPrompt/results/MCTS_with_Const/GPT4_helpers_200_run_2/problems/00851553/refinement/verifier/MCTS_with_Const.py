import cadquery as cq

# The original checker indicates two solids; most likely the rod and main body are not actually touching (not fused)
# so the rod must be positioned exactly so it touches both legs, and all features must be fused into one solid.

# Main parameters
main_length = 1.05974
main_width = 0.362338
main_height = main_width  # upper part depth

# Create the main (upper) body
main = cq.Workplane('XY').box(main_length, main_width, main_height)

# Pocket (hollow region)
pocket_length = 0.954546
pocket_width = 0.261039
pocket_depth = 0.314632
# Pocket center: at center of main, but pocket is not as deep as main
pocket_z_offset = (main_height - pocket_depth) / 2
main = main.faces('>Z').workplane(offset=-pocket_z_offset).rect(pocket_length, pocket_width).cutBlind(-pocket_depth)

# Legs
leg_length = 0.041039
leg_width = 0.136796
leg_height = 0.314632
leg_offset_y = 0  # Centered in Y
leg_offset_x = (main_length / 2) - (leg_length / 2)  # positions legs at left and right edges
leg_z = -(main_height / 2) - (leg_height / 2)   # Touching bottom of main body

# Left leg
left_leg = (
    cq.Workplane('XY')
    .transformed(offset=(-leg_offset_x, leg_offset_y, leg_z))
    .box(leg_length, leg_width, leg_height)
)

# Right leg
right_leg = (
    cq.Workplane('XY')
    .transformed(offset=(leg_offset_x, leg_offset_y, leg_z))
    .box(leg_length, leg_width, leg_height)
)

# Fuse legs to main body
main = main.union(left_leg).union(right_leg)

# Rod
rod_diameter = 0.108522  # slightly less than leg width
# Distance between leg centers:
dist_between_legs = 2 * leg_offset_x
rod_length = dist_between_legs
# Rod is centered in Y between the two legs, Z at the bottom of legs (minus half rod diameter)
rod_center_z = leg_z - (leg_height / 2) + (rod_diameter / 2)
rod = (
    cq.Workplane('XY')
    .workplane(offset=rod_center_z)
    .transformed(rotate=(0,90,0))
    .center(0, 0)
    .cylinder(height=rod_length, radius=rod_diameter/2, centered=True)
)
# Position rod between legs
main = main.union(rod)

result = main
result.val().exportStl('MCTS_with_Const.stl')
