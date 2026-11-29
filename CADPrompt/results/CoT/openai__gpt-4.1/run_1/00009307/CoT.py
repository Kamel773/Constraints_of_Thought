import cadquery as cq

# Table top dimensions
length = 1.5
width = 0.32143
table_height = 0.064286

# Leg dimensions
leg_length = 0.064286
leg_width = 0.32143
leg_height = 0.47129

# Table top (surface)
top = cq.Workplane("XY").box(length, width, table_height)

# Leg positions (1/3 from each end)
leg_offset_from_edge = length / 3
leg_y = 0  # centered along width
leg_z = -(table_height / 2 + leg_height / 2)  # under the table

# Left leg center x position
left_leg_x = -length / 2 + leg_offset_from_edge
# Right leg center x position
right_leg_x = length / 2 - leg_offset_from_edge

# Create left leg
left_leg = (
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height)
    .translate((left_leg_x, leg_y, leg_z))
)

# Create right leg
right_leg = (
    cq.Workplane("XY")
    .box(leg_length, leg_width, leg_height)
    .translate((right_leg_x, leg_y, leg_z))
)

# Combine all parts
desk = top.union(left_leg).union(right_leg)

desk.val().exportStl("CoT.stl")
