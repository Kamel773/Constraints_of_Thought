import cadquery as cq

# Step dimensions
total_length = 0.75
width = 0.5
step_height = 0.25

# Lengths of each step
length1 = total_length
length2 = total_length - step_height
length3 = total_length - 2*step_height

# Define the lower left corner
x0, y0 = 0, 0

# Build the side profile as a closed wire (2D)
points = [
    (x0, y0),  # bottom left of base
    (x0 + length1, y0),  # bottom right of base
    (x0 + length1, y0 + width),  # top right of base
    (x0 + length2, y0 + width),  # right of second step
    (x0 + length2, y0 + 2*width),  # top right of second step
    (x0 + length3, y0 + 2*width),  # right of third step
    (x0 + length3, y0 + 3*width),  # top right of third step
    (x0, y0 + 3*width),  # top left of third step
    (x0, y0 + 2*width),  # left of second step
    (x0, y0 + width),    # left of base
]

# Create the 2D profile
dwg = cq.Workplane("XY").polyline(points).close()

# Extrude the profile
pedestal = dwg.extrude(step_height)

# Translate to the final position
pedestal = pedestal.translate((0.375, -0.25, -0.020659))

# Export as STL
pedestal.val().exportStl("CoT_RS.stl")