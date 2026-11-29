import cadquery as cq
import math

# Step 1: Draw the rectangle base
rect_width = 0.399631
rect_height = 0.091591

# Step 2: The longer edge is the width (horizontal), so base edge is along X axis.
# Rectangle will be drawn centered at (0, 0)

# Step 3: Define the semi-hexagon parameters
semihex_length = (2/3) * rect_width  # length along the rectangle's long edge
semihex_max_width = 0.188808         # outwards from rectangle
extrude_height = 0.133054

# Calculate rectangle's lower left corner (for later positioning)
rect_x0 = -rect_width/2
rect_y0 = -rect_height/2

# Step 4: Create the rectangle profile AS A SOLID (extruded, so we can use boolean ops)
rect_profile = (
    cq.Workplane("XY")
    .rect(rect_width, rect_height)
    .extrude(extrude_height)
)

# Step 5: Create the semi-hexagon profile and extrude it
# The base of the semi-hexagon starts at the rectangle's lower left corner and goes along X for semihex_length
# The semi-hexagon is a triangle in this implementation

def semihex_points(length, height):
    # Points start from (0, 0), base along X, upwards in +Y
    base_left = (0, 0)
    base_right = (length, 0)
    top = (length/2, height)
    return [
        base_left,
        base_right,
        top
    ]

# Place the semi-hexagon at the lower left corner of the rectangle
semihex_base_x = rect_x0
semihex_base_y = rect_y0

semihex_pts = semihex_points(semihex_length, semihex_max_width)

# Shift the semi-hexagon to the correct position
semihex_pts = [
    (x + semihex_base_x, y + semihex_base_y)
    for (x, y) in semihex_pts
]

# Create the semi-hexagon as a solid (extrude the polygon)
semihex_profile = (
    cq.Workplane("XY")
    .polyline(semihex_pts)
    .close()
    .extrude(extrude_height)
)

# Step 6: Combine the solids
profile = rect_profile.union(semihex_profile)

# Export the solid as STL
profile.val().exportStl("Const.stl")