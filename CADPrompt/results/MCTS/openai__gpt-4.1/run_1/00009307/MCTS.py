import cadquery as cq

# Parameters
table_length = 1.5
table_width = 0.32143
table_height = 0.064286
leg_length = 0.064286
leg_width = table_width
leg_height = 0.47129

# Tabletop (centered at origin)
tabletop = (
    cq.Workplane("XY")
    .rect(table_length, table_width)
    .extrude(table_height)
)

# Leg positions: Each leg is 1/3 of the table length from the respective end
leg_offset_from_end = table_length / 3 / 2  # distance from end to leg center
leg_x_left = -table_length / 2 + leg_offset_from_end
leg_x_right = table_length / 2 - leg_offset_from_end
leg_z = -leg_height  # position so top face is flush with bottom of tabletop (tabletop at z=0 to z=table_height)

# First leg (left)
leg1 = (
    cq.Workplane("XY")
    .rect(leg_length, leg_width)
    .extrude(leg_height)
    .translate((leg_x_left, 0, leg_z))
)

# Second leg (right)
leg2 = (
    cq.Workplane("XY")
    .rect(leg_length, leg_width)
    .extrude(leg_height)
    .translate((leg_x_right, 0, leg_z))
)

# Assemble desk
desk = tabletop.union(leg1).union(leg2)

# Export as STL
desk.val().exportStl("MCTS.stl")