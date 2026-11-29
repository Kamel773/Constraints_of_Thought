import cadquery as cq

# Dimensions
total_length = 0.75
step_height = 0.25
step_depth = 0.5

# Lengths of each step
step1_length = total_length
step2_length = total_length - 0.25
step3_length = total_length - 0.25 * 2

# Define the points of the side profile (starting from bottom left, going clockwise)
points = [
    (0, 0),  # Bottom left of base
    (step1_length, 0),  # Bottom right of base
    (step1_length, step_height),  # Top right of base (bottom of 2nd step)
    (step2_length, step_height),  # Bottom right of 2nd step
    (step2_length, step_height * 2),  # Top right of 2nd step (bottom of 3rd step)
    (step3_length, step_height * 2),  # Bottom right of 3rd step
    (step3_length, step_height * 3),  # Top right of 3rd step
    (0, step_height * 3),  # Top left of 3rd step
    (0, 0)  # Close the profile
]

# Create the 2D profile
profile = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# Extrude the profile by the depth
pedestal = profile.extrude(step_depth)

# Translate to the specified position
pedestal = pedestal.translate((0.375, -0.25, -0.020659))

# Export as STL
pedestal.val().exportStl("CoT.stl")
