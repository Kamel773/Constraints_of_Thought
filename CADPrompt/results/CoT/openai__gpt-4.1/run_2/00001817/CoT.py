import cadquery as cq

# Table top dimensions
length = 1.20302
width = 0.55872
top_thickness = 0.020134

# Leg dimensions
leg_side = 0.060403
leg_height = 0.75

# Create table top centered at origin, top face at z = top_thickness
tabletop = (
    cq.Workplane("XY")
    .box(length, width, top_thickness)
)

# Calculate leg positions (from center to corners)
x_offset = (length / 2) - (leg_side / 2)
y_offset = (width / 2) - (leg_side / 2)
z_offset = -(top_thickness / 2) - (leg_height / 2)  # Attach legs to bottom of tabletop

# Make 4 legs
leg = cq.Workplane("XY").box(leg_side, leg_side, leg_height)

legs = (
    cq.Workplane("XY")
    .union(leg.translate(( x_offset,  y_offset, z_offset)))
    .union(leg.translate(( x_offset, -y_offset, z_offset)))
    .union(leg.translate((-x_offset,  y_offset, z_offset)))
    .union(leg.translate((-x_offset, -y_offset, z_offset)))
)

# Combine tabletop and legs
result = tabletop.union(legs)

# Export as STL
result.val().exportStl("CoT.stl")
