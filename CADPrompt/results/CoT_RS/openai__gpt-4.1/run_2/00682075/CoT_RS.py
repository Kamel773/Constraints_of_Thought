import cadquery as cq

# Dimensions
total_length = 0.75
step_width = 0.5
step_height = 0.25

# Step lengths
length1 = total_length               # base
length2 = total_length - 0.25        # middle step
length3 = total_length - 0.25 * 2    # top step

# Heights for each level
z0 = 0
z1 = step_height
z2 = step_height * 2

# Start from origin (0,0)
# Build the profile points clockwise from bottom left
points = [
    (0, 0),                                 # Bottom left of base
    (length1, 0),                           # Bottom right of base
    (length1, step_height),                 # Up to first step
    (length2, step_height),                 # Left to next step
    (length2, step_height * 2),             # Up to second step
    (length3, step_height * 2),             # Left to top step
    (length3, step_height * 3),             # Top left
    (0, step_height * 3),                   # Top left corner
    (0, 0)                                  # Close profile
]

# Create the 2D profile
profile = (
    cq.Workplane("XY")
      .polyline(points)
      .close()
      .extrude(step_width)
)

# Translate to the specified position
pedestal = profile.translate((0.375, -0.25, -0.020659))

# Export as STL
pedestal.val().exportStl("CoT_RS.stl")