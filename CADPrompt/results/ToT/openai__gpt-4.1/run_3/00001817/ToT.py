import cadquery as cq

# Table top dimensions
length = 1.20302
width = 0.55872
top_thickness = 0.020134

# Leg dimensions
leg_size = 0.060403
leg_height = 0.75

# Create the table top (centered at origin)
table_top = (cq.Workplane("XY")
    .box(length, width, top_thickness)
)

# Calculate corner positions for legs
x_offset = (length / 2) - (leg_size / 2)
y_offset = (width / 2) - (leg_size / 2)
z_top = -(top_thickness / 2) - (leg_height / 2)

leg_positions = [
    ( x_offset,  y_offset),
    (-x_offset,  y_offset),
    (-x_offset, -y_offset),
    ( x_offset, -y_offset),
]

# Create the four legs
legs = cq.Workplane("XY")
for x, y in leg_positions:
    legs = legs.union(
        cq.Workplane("XY")
        .center(x, y)
        .box(leg_size, leg_size, leg_height)
        .translate((0, 0, z_top))
    )

# Combine tabletop and legs
table = table_top.union(legs)

# Export as STL
table.val().exportStl("ToT.stl")