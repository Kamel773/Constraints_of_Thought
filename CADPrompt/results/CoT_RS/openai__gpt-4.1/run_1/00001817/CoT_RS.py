import cadquery as cq

# Table top dimensions
length = 1.20302
width = 0.55872
top_thickness = 0.020134

# Leg dimensions
leg_side = 0.060403
leg_height = 0.75

# Create table top
result = cq.Workplane("XY").box(length, width, top_thickness)

# Calculate leg positions (centered at corners, flush with tabletop bottom)
x_leg_offset = (length/2) - (leg_side/2)
y_leg_offset = (width/2) - (leg_side/2)
z_leg_base = - (top_thickness/2) - (leg_height/2)

leg_positions = [
    ( x_leg_offset,  y_leg_offset),
    ( x_leg_offset, -y_leg_offset),
    (-x_leg_offset,  y_leg_offset),
    (-x_leg_offset, -y_leg_offset)
]

# Add the four legs
for x, y in leg_positions:
    result = result.union(
        cq.Workplane("XY")
        .transformed(offset=(x, y, z_leg_base))
        .box(leg_side, leg_side, leg_height)
    )

# Export to STL
result.val().exportStl("CoT_RS.stl")