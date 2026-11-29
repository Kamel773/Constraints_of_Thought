import cadquery as cq

# Step 1: Define dimensions
base_length = 0.75        # X (length of base step)
base_width = 0.658737     # Y (width, depth of pedestal)
base_height = 0.284211    # Z (height of first step)
step2_length = 0.347368   # X (length of second step)
step2_height = 0.135789   # Z (height of second step)

# Step 2: Create the 2D side profile using two rectangles
# We'll build the profile in the XZ plane and later extrude along Y
profile = (
    cq.Workplane("XZ")
    # Draw base rectangle (starts at (0,0))
    .moveTo(0, 0)
    .lineTo(base_length, 0)
    .lineTo(base_length, base_height)
    # Step up to the second step, left side
    .lineTo(step2_length, base_height)
    .lineTo(step2_length, base_height + step2_height)
    .lineTo(0, base_height + step2_height)
    .close()
)

# Step 6: Extrude the profile along Y-axis (width)
result = profile.extrude(base_width)

# Export to STL
result.val().exportStl("Const.stl")