import cadquery as cq

# Step 1: Sketch a 1.5 by 1.5 unit square on the XY plane
square = (
    cq.Workplane("XY")
    .rect(1.5, 1.5)
    .extrude(0.09375)
)

# Step 2: Define coordinates for the triangle to cut
# The square's bottom-left corner is at (-0.75, -0.75), bottom-right at (0.75, -0.75), top-right at (0.75, 0.75)
# Triangle's right angle at bottom-right (0.75, -0.75)
# One leg 1.125 units left along bottom edge: (0.75 - 1.125, -0.75) = (-0.375, -0.75)
# Other leg 1.3125 units up along right edge: (0.75, -0.75 + 1.3125) = (0.75, 0.5625)
triangle_pts = [
    (0.75, -0.75),    # right angle at bottom-right
    (-0.375, -0.75),  # left along bottom edge
    (0.75, 0.5625),   # up along right edge
]

# Step 3: Cut the triangle from the square
result = (
    square.faces('>Z')
    .workplane(origin=(0,0,0))  # Sketch on the top face at z=0.09375, but cut through all
    .polyline(triangle_pts)
    .close()
    .cutBlind(-0.09375)
)

# Export the result to STL
result.val().exportStl("MCTS.stl")