import cadquery as cq

# Dimensions
base_length = 0.75
base_width = 0.5
step_height = 0.25

# Calculate lengths for each step
step1_length = base_length
step2_length = base_length - 0.25
step3_length = base_length - 0.25*2

# Build the side profile by defining the points
# Start from bottom left and go clockwise
points = [
    (0, 0),  # Bottom left of step 1
    (step1_length, 0),  # Bottom right of step 1
    (step1_length, step_height),  # Top right of step 1
    (step2_length, step_height),  # Top right of step 2
    (step2_length, step_height*2),  # Top right of step 2
    (step3_length, step_height*2),  # Top right of step 3
    (step3_length, step_height*3),  # Top left of step 3
    (0, step_height*3),  # Top left of profile
    (0, 0)  # Close the profile
]

# Create the 2D profile
profile = (
    cq.Workplane("XY")
      .polyline(points)
      .close()
      .extrude(base_width)
)

# Move the object to the requested position
pedestal = profile.translate((0.375, -0.25, -0.020659))

# Export STL
pedestal.val().exportStl("CoT_RS.stl")