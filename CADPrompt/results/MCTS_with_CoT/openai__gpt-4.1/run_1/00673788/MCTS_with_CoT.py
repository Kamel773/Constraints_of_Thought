import cadquery as cq
# Step 1: Create a 1.5 x 1.5 square on the XY plane
square = cq.Workplane('XY').rect(1.5, 1.5)
# Step 2: Extrude the square to 0.09375 units height
solid = square.extrude(0.09375)
# Step 3: Define the right triangle to cut from the bottom-right corner
# The bottom-left of the square is at (-0.75, -0.75), bottom-right at (0.75, -0.75), top-right at (0.75, 0.75), top-left at (-0.75, 0.75)
# The triangle's right angle is at (0.75, -0.75)
triangle_pts = [
    (0.75, -0.75),  # right angle at bottom-right
    (0.75 - 1.125, -0.75),  # left along bottom edge
    (0.75, -0.75 + 1.3125)  # up along right edge
]
# Create the triangle as a workplane on the top face
triangle = (
    cq.Workplane('XY')
    .moveTo(*triangle_pts[0])
    .lineTo(*triangle_pts[1])
    .lineTo(*triangle_pts[2])
    .close()
)
# Cut the triangle down through the entire thickness
result = solid.cut(triangle.extrude(0.09375 + 0.01))
result.val().exportStl("MCTS_with_CoT.stl")