import cadquery as cq

# Tabletop dimensions
length = 1.5
width = 0.32143
tabletop_height = 0.064286

# Leg dimensions
leg_length = 0.064286
leg_width = width
leg_height = 0.47129

# Positions
# The outer edge of each leg is 1/3 of the tabletop length (0.5 units) from the respective end
left_leg_outer_x = -length/2 + 0.5
right_leg_outer_x = length/2 - 0.5
# Since leg_length extrudes in both directions from the center, center X = outer_edge_x + leg_length/2
left_leg_center_x = left_leg_outer_x + leg_length/2
right_leg_center_x = right_leg_outer_x - leg_length/2
# The tabletop top is at z = tabletop_height/2, so place legs so their tops are flush with the tabletop bottom
leg_center_z = -tabletop_height/2 - leg_height/2

# Create tabletop
result = cq.Workplane("XY").box(length, width, tabletop_height)

# Add left leg
result = result.union(
    cq.Workplane("XY").transformed(offset=(left_leg_center_x, 0, leg_center_z)).box(leg_length, leg_width, leg_height)
)

# Add right leg
result = result.union(
    cq.Workplane("XY").transformed(offset=(right_leg_center_x, 0, leg_center_z)).box(leg_length, leg_width, leg_height)
)

result.val().exportStl("MCTS_with_CoT.stl")