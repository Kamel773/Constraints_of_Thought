import cadquery as cq

# Step 1: Create the large square base
square_size = 1.5
base = cq.Workplane("XY").rect(square_size, square_size).extrude(0.09375)

# Step 2: Define the triangle to cut from the bottom-right corner
# The square's lower-left corner is at (-0.75, -0.75), lower-right is at (0.75, -0.75), upper-right at (0.75, 0.75)
# Triangle vertices:
# 1. Bottom-right corner: (0.75, -0.75)
# 2. Along bottom edge, left: (0.75 - 1.125, -0.75) = (-0.375, -0.75)
# 3. Along right edge, up: (0.75, -0.75 + 1.3125) = (0.75, 0.5625)
triangle_pts = [
    (0.75, -0.75),           # Bottom-right corner
    (-0.375, -0.75),         # Along bottom edge
    (0.75, 0.5625)           # Along right edge
]

triangle = (
    cq.Workplane("XY")
    .polyline(triangle_pts)
    .close()
    .extrude(0.09375)
)

# Step 3: Cut the triangle from the base
result = base.cut(triangle)

# Export the result
result.val().exportStl("CoT.stl")
