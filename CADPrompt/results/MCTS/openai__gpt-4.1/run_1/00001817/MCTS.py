import cadquery as cq

# Table top dimensions
length = 1.20302
width = 0.55872
top_thickness = 0.020134

# Leg dimensions
leg_side = 0.060403
leg_height = 0.75

# Calculate leg positions (legs inset flush with each corner)
# The position is relative to the center of the tabletop
x_offset = (length / 2) - (leg_side / 2)
y_offset = (width / 2) - (leg_side / 2)

# Create the table top
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(top_thickness)
)

# Function to add a leg at a given corner

def add_leg(obj, x_sign, y_sign):
    x = x_sign * x_offset
    y = y_sign * y_offset
    return obj.union(
        cq.Workplane("XY")
        .center(x, y)
        .workplane(offset=-leg_height)
        .rect(leg_side, leg_side)
        .extrude(leg_height)
    )

# Add four legs at each corner
for x_sign, y_sign in [(-1, -1), (1, -1), (1, 1), (-1, 1)]:
    result = add_leg(result, x_sign, y_sign)

# Export as STL
result.val().exportStl("MCTS.stl")