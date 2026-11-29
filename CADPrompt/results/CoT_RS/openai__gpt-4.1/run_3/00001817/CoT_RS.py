import cadquery as cq

# Table top dimensions
length = 1.20302
width = 0.55872
top_thickness = 0.020134

# Leg dimensions
leg_side = 0.060403
leg_height = 0.75

# Create the table top, centered at (0, 0, 0)
table_top = (
    cq.Workplane("XY")
    .box(length, width, top_thickness)
)

# Calculate offsets for leg positions (relative to table top center)
x_offset = (length / 2) - (leg_side / 2)
y_offset = (width / 2) - (leg_side / 2)

# Z position of the bottom of the tabletop
z_top = -(top_thickness / 2)
z_leg = z_top - (leg_height / 2)

# Create the four legs and position them at each corner
leg_positions = [
    ( x_offset,  y_offset),  # Front right
    ( x_offset, -y_offset),  # Back right
    (-x_offset,  y_offset),  # Front left
    (-x_offset, -y_offset),  # Back left
]

legs = cq.Workplane("XY")
for (x, y) in leg_positions:
    legs = legs.union(
        cq.Workplane("XY")
        .center(x, y)
        .box(leg_side, leg_side, leg_height)
        .translate((0, 0, z_leg))
    )

# Combine table top and legs
table = table_top.union(legs)

# Export to STL
table.val().exportStl("CoT_RS.stl")
