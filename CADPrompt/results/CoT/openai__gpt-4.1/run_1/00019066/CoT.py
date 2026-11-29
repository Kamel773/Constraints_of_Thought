import cadquery as cq

# Step 1: Create the base rectangle and extrude it
length = 0.345        # Length of the base rectangle
width = 0.0024        # Width of the base rectangle
thickness = 0.002     # Marginal extrusion thickness (assumed small, e.g., 0.002 units)

base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(thickness)
)

# Step 2: Add the small rectangular rod at one corner, pointing upwards
rod_width = 0.00375   # Width of the rod
rod_depth = 0.0075    # Depth of the rod
rod_height = 0.75     # Height of the rod (3x the length: 3 * 0.345 = 1.035, but you specified 0.75 units)
# Use specified height, though it's less than 3*length

# Position the rod at the top right corner of the base rectangle
rod_pos_x = (length / 2) - (rod_width / 2)
rod_pos_y = (width / 2) - (rod_depth / 2)
rod_pos_z = thickness  # Place the rod on top of the base

rod = (
    cq.Workplane("XY")
    .workplane(offset=rod_pos_z)
    .center(rod_pos_x, rod_pos_y)
    .rect(rod_width, rod_depth)
    .extrude(rod_height)
)

# Combine base and rod
result = base.union(rod)

# Export as STL
result.val().exportStl("CoT.stl")