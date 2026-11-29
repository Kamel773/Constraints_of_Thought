import cadquery as cq

# Dimensions
base_length = 0.9375    # X axis (length)
base_width = 1.5        # Y axis (width)
base_height = 0.375     # Z axis (height)

l_arm1_length = 0.234375      # Short arm (X)
l_arm1_height = 0.328125      # Short arm (Y)
l_arm2_length = base_length   # Long arm (X)

# Start modeling
# 1. Create the base rectangle and extrude
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# 2. Create the L-shaped profile on top of the base, aligned to one corner
# We will align the L to the (-base_length/2, -base_width/2) corner
# The 'L' shape will be composed of two rectangles forming the arms

# Create the 'L'-shape as a 2D sketch
l_shape = (
    cq.Workplane("XY")
    .moveTo(-base_length/2, -base_width/2)  # Move to the bottom-left corner of the base block
    # Draw two rectangles to create the 'L' profile
    .rect(l_arm1_length, l_arm1_height, centered=False)  # first arm, at the corner
    .rect(l_arm2_length, l_arm1_height, centered=False)  # second arm, along X, sharing bottom edge
    .combine()  # merge into one profile
)

# 3. Position this sketch on top of the base block
l_shape_on_top = l_shape.translate((0, 0, base_height))

# 4. Extrude the 'L' shape upwards (let's assume the height is l_arm1_height, matching provided step)
l_block = l_shape_on_top.extrude(l_arm1_height)

# 5. Combine base and L-block
result = base.union(l_block)

# 6. Center the entire structure vertically by half the height of the base block
result = result.translate((0, 0, base_height/2))

# 7. Export as STL
result.val().exportStl("MCTS.stl")