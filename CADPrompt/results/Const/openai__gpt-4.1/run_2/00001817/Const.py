import cadquery as cq

# Table top dimensions
table_length = 1.20302
table_width = 0.55872
table_height = 0.020134

# Leg dimensions
leg_length = 0.060403  # square cross-section
leg_width = 0.060403
leg_height = 0.75

# Origin: center of table top at (0, 0, 0)
# Table top is centered at origin, so its bottom is at z = -table_height/2

table_top = (
    cq.Workplane("XY")
    .box(table_length, table_width, table_height, centered=(True, True, True))
)

# Calculate positions for the legs (relative to table center)
half_table_x = table_length / 2
half_table_y = table_width / 2
half_leg_x = leg_length / 2
half_leg_y = leg_width / 2

# The bottom surface of the table top
bottom_of_table = -table_height / 2
# The top of each leg should touch the bottom_of_table, so the leg's center is:
leg_center_z = bottom_of_table - (leg_height / 2)

# Leg positions (corners)
leg_positions = [
    # (x, y)
    (-half_table_x + half_leg_x, -half_table_y + half_leg_y),  # leg1: bottom-left
    ( half_table_x - half_leg_x, -half_table_y + half_leg_y),  # leg2: bottom-right
    (-half_table_x + half_leg_x,  half_table_y - half_leg_y),  # leg3: top-left
    ( half_table_x - half_leg_x,  half_table_y - half_leg_y),  # leg4: top-right
]

legs = []
for (x, y) in leg_positions:
    leg = (
        cq.Workplane("XY")
        .box(leg_length, leg_width, leg_height, centered=(True, True, True))
        .translate((x, y, leg_center_z))
    )
    legs.append(leg)

# Combine all parts
assembly = table_top
for leg in legs:
    assembly = assembly.union(leg)

# Export the solid
assembly.val().exportStl("Const.stl")