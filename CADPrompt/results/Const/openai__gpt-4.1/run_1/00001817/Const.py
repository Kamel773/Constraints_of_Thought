import cadquery as cq

# Table top dimensions
table_length = 1.20302
table_width = 0.55872
table_height = 0.020134

# Leg dimensions
leg_size = 0.060403  # Square cross-section
leg_height = 0.75

# Create the table top, centered at (0, 0, 0), bottom at z=0
table_top = (
    cq.Workplane("XY")
    .rect(table_length, table_width)
    .extrude(table_height)
)

# Calculate Z position for leg base (bottom of tabletop)
leg_z = 0  # Legs start at the same z as the bottom of the tabletop

# Calculate positions for each leg
x_offset = 0.5 * table_length - 0.5 * leg_size
y_offset = 0.5 * table_width - 0.5 * leg_size

# Create all four legs
leg1 = (
    cq.Workplane("XY")
    .center(-x_offset, -y_offset)
    .rect(leg_size, leg_size)
    .extrude(leg_height)
)

leg2 = (
    cq.Workplane("XY")
    .center(x_offset, -y_offset)
    .rect(leg_size, leg_size)
    .extrude(leg_height)
)

leg3 = (
    cq.Workplane("XY")
    .center(-x_offset, y_offset)
    .rect(leg_size, leg_size)
    .extrude(leg_height)
)

leg4 = (
    cq.Workplane("XY")
    .center(x_offset, y_offset)
    .rect(leg_size, leg_size)
    .extrude(leg_height)
)

# Move all legs so their tops meet the bottom of the tabletop (z=0)
# Each leg is extruded up from z=0 to z=leg_height, so just leave at default position

# Union all parts
result = (
    table_top
    .union(leg1)
    .union(leg2)
    .union(leg3)
    .union(leg4)
)

# Export to STL
result.val().exportStl("Const.stl")