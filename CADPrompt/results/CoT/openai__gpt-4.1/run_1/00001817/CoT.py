import cadquery as cq

# Table top dimensions
length = 1.20302
width = 0.55872
top_thickness = 0.020134

# Leg dimensions
leg_size = 0.060403
leg_height = 0.75

# Create the table top, centered at the origin (XY), top face at Z = top_thickness
tabletop = (
    cq.Workplane("XY")
    .box(length, width, top_thickness)
)

# Calculate leg positions (from center to corner)
x_offset = (length - leg_size) / 2
y_offset = (width - leg_size) / 2
z_offset = - (top_thickness / 2) - (leg_height / 2)  # attach legs to bottom of tabletop

# Leg positions
leg_coords = [
    ( x_offset,  y_offset),
    ( x_offset, -y_offset),
    (-x_offset,  y_offset),
    (-x_offset, -y_offset)
]

legs = cq.Workplane("XY")
for x, y in leg_coords:
    leg = (
        cq.Workplane("XY")
        .center(x, y)
        .box(leg_size, leg_size, leg_height)
        .translate((0, 0, z_offset))
    )
    legs = legs.union(leg)

# Combine tabletop and legs
result = tabletop.union(legs)

# Export as STL
result.val().exportStl("CoT.stl")
