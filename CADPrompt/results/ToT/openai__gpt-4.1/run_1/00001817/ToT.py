import cadquery as cq

# Table top dimensions
length = 1.20302
width = 0.55872
top_thickness = 0.020134

# Leg dimensions
leg_size = 0.060403
leg_height = 0.75

# Create table top
result = cq.Workplane("XY").box(length, width, top_thickness)

# Compute offset from center for legs
x_leg_offset = (length / 2) - (leg_size / 2)
y_leg_offset = (width  / 2) - (leg_size / 2)
z_leg_offset = -(top_thickness / 2) - (leg_height / 2)

# Leg positions (relative to table center)
leg_positions = [
    ( x_leg_offset,  y_leg_offset),
    (-x_leg_offset,  y_leg_offset),
    (-x_leg_offset, -y_leg_offset),
    ( x_leg_offset, -y_leg_offset),
]

# Add all four legs
for x, y in leg_positions:
    leg = (cq.Workplane("XY")
           .box(leg_size, leg_size, leg_height)
           .translate((x, y, z_leg_offset)))
    result = result.union(leg)

# Export to STL
result.val().exportStl("ToT.stl")