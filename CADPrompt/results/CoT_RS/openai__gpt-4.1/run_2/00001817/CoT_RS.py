import cadquery as cq

# Table top dimensions
length = 1.20302
width = 0.55872
top_thickness = 0.020134

# Leg dimensions
leg_size = 0.060403
leg_height = 0.75

# Create the table top
result = cq.Workplane("XY").box(length, width, top_thickness)

# Calculate leg positions (relative to center)
leg_offset_x = (length / 2) - (leg_size / 2)
leg_offset_y = (width / 2) - (leg_size / 2)

# Z position for legs (bottom of the table top)
leg_z = -(top_thickness / 2) - (leg_height / 2)

# List of corner positions
leg_positions = [
    ( leg_offset_x,  leg_offset_y),
    ( leg_offset_x, -leg_offset_y),
    (-leg_offset_x,  leg_offset_y),
    (-leg_offset_x, -leg_offset_y)
]

# Add legs
for x, y in leg_positions:
    result = result.union(
        cq.Workplane("XY")
        .transformed(offset=(x, y, leg_z))
        .box(leg_size, leg_size, leg_height)
    )

# Export as STL
result.val().exportStl("CoT_RS.stl")