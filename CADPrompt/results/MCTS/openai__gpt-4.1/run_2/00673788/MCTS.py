import cadquery as cq

# Step 1: Sketch a 1.5 by 1.5 unit square on the XY plane
square_size = 1.5
base = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(0.09375)
)

# Step 2: Define the right triangle to cut from the bottom-right corner
# The square spans from (-0.75, -0.75) to (0.75, 0.75)
# Bottom-right corner is at (0.75, -0.75)
# One leg: 1.125 units left along bottom edge
# Other leg: 1.3125 units up along right edge
triangle_pts = [
    (0.75, -0.75),  # right angle at bottom-right corner
    (0.75 - 1.125, -0.75),  # left along bottom edge
    (0.75, -0.75 + 1.3125),  # up along right edge
]

# Step 3: Cut the triangle from the base
result = (
    base.faces("+Z")
    .workplane()
    .polyline(triangle_pts)
    .close()
    .cutBlind(-0.09375)
)

# Export as STL
result.val().exportStl("MCTS.stl")