import cadquery as cq
# This script creates a three-step pedestal as described in the request.
# Each step is a rectangle stacked on the previous, reducing in length by 0.25 units at each step.

base_length = 0.75
step_width = 0.5
step_height = 0.25  # Each step is 0.25 units tall (since total height is 0.75 and 3 steps)
extrude_depth = 0.25  # Extrude along Z

# The side profile (XZ plane) is drawn, with Y as the 'width' direction.
# Bottom left corner is (0, 0)

# Calculate the Y extents (width direction, stays constant at 0.5)
# Profile points (XZ plane):
# Start at bottom left, go right along X for full base, then up, back for 2nd and 3rd step, then down to close

pts = [
    (0, 0),  # Bottom left corner
    (base_length, 0),  # Bottom right corner
    (base_length, step_height),  # Up 1st step
    (base_length - 0.25, step_height),  # Left to 2nd step
    (base_length - 0.25, step_height * 2),  # Up 2nd step
    (base_length - 0.5, step_height * 2),  # Left to 3rd step
    (base_length - 0.5, step_height * 3),  # Up 3rd step (top left)
    (0, step_height * 3),  # Top left corner
    (0, 0)  # Close profile
]

# Create the stepped profile on XZ (front view) and extrude along Y (width)
profile = cq.Workplane("XZ").polyline(pts).close()
solid = profile.extrude(step_width)

# Translate to requested position
result = solid.translate((0.375, -0.25, -0.020659))

# Export the model as STL
result.val().exportStl("MCTS_with_Const.stl")
