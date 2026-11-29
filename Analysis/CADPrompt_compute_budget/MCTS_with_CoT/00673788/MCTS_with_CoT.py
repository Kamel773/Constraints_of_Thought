import cadquery as cq
# Step 1: Create the 1.5 by 1.5 unit square on XY
square = cq.Workplane("XY").rect(1.5, 1.5).extrude(0.09375)
# Step 2 and 3: Cut the specified right triangle from the bottom-right corner
# The square's bottom-left is at (-0.75, -0.75), bottom-right at (0.75, -0.75), top-right at (0.75, 0.75)
# Triangle vertices:
#   Right angle: (0.75, -0.75)
#   Along bottom: (0.75 - 1.125, -0.75) = (-0.375, -0.75)
#   Up right edge: (0.75, -0.75 + 1.3125) = (0.75, 0.5625)
triangle_pts = [
    (0.75, -0.75),               # right angle at bottom-right
    (-0.375, -0.75),             # left along bottom edge
    (0.75, 0.5625)               # up along right edge
]
triangle = (
    cq.Workplane("XY")
    .moveTo(triangle_pts[0][0], triangle_pts[0][1])
    .lineTo(triangle_pts[1][0], triangle_pts[1][1])
    .lineTo(triangle_pts[2][0], triangle_pts[2][1])
    .close()
    .extrude(0.09375)
)
result = square.cut(triangle)
result.val().exportStl("MCTS_with_CoT.stl")