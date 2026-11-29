from cadquery import cq

# Define the table dimensions
length = 1.5
width = 0.32143
height = 0.064286

# Create the table surface
table = cq.Workplane("XY").rect(length, width).extrude(height)

# Define the leg dimensions
leg_length = 0.064286
leg_width = 0.32143
leg_height = 0.47129

# Calculate the position of the left and right legs
left_leg_x = -0.75
left_leg_y = -0.160715
left_leg_z = 0
right_leg_x = 0.75
right_leg_y = -0.160715
right_leg_z = 0

# Create the left and right legs
left_leg = cq.Workplane("XY").rect(leg_length, leg_width).extrude(leg_height).translate((left_leg_x, left_leg_y, left_leg_z))
right_leg = cq.Workplane("XY").rect(leg_length, leg_width).extrude(leg_height).translate((right_leg_x, right_leg_y, right_leg_z))

# Combine the table surface and the two legs to form the complete desk
desk = table.union(left_leg).union(right_leg)

desk.val().exportStl("Const.stl")