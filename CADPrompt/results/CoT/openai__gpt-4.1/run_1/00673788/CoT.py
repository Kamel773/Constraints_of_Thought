import cadquery as cq

# Step 1: Create the large square
square_length = 1.5
height = 0.09375
result = cq.Workplane("XY").rect(square_length, square_length).extrude(height)

# Step 2: Define the right triangle to cut from the bottom-right corner
# The right angle is at (1.5, 0), base is 1.125 along X, height is 1.3125 along Y
triangle_pts = [
    (1.5, 0),                     # Bottom-right corner (right angle)
    (1.5 - 1.125, 0),             # Move left along bottom edge
    (1.5, 0 + 1.3125)             # Move up along right edge
]

# Create the triangle as a wire, then extrude it for the cut
triangle = (
    cq.Workplane("XY")
    .polyline(triangle_pts + [triangle_pts[0]])
    .close()
    .extrude(height)
)

# Step 3: Cut the triangle from the square
result = result.cut(triangle)

# Export the result
result.val().exportStl("CoT.stl")
