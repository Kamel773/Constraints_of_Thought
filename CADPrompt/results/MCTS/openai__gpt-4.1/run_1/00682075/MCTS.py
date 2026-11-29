import cadquery as cq

# Dimensions
total_length = 0.75
width = 0.5
step_height = 0.25
extrude_depth = 0.25

# Step widths
step1_length = total_length
step2_length = total_length - 0.25
step3_length = total_length - 0.25 * 2

# Heights of each step
h1 = 0      # bottom of base
h2 = step_height       # bottom of step 2
h3 = step_height * 2   # bottom of step 3
h4 = step_height * 3   # top of step 3

# Y positions (we will draw in X (length) and Z (height), then extrude along Y)
# Build the profile as a closed polyline, starting from bottom-left, going clockwise
profile_points = [
    # Base rectangle
    (0, h1),
    (step1_length, h1),
    (step1_length, h2),
    # Step 2
    (step2_length, h2),
    (step2_length, h3),
    # Step 3
    (step3_length, h3),
    (step3_length, h4),
    (0, h4),
    (0, h1)  # Close the shape
]

# Start a 2D workplane (XY, but we'll treat Y as Z, and extrude along Y)
# For clarity, we will draw in the XZ plane and extrude along Y
result = (
    cq.Workplane("XZ")
    .polyline(profile_points)
    .close()
    .extrude(width)
)

# Now, extruding in +Y means the model spans from Y=0 to Y=0.5. We translate accordingly.
# Apply the final translation
result = result.translate((0.375, -0.25, -0.020659))

# Export as STL
result.val().exportStl("MCTS.stl")