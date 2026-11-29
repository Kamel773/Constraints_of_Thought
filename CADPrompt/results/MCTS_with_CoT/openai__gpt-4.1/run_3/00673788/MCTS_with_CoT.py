import cadquery as cq

# Step 1: Create a 1.5 x 1.5 square base on the XY plane
square = cq.Workplane("XY").rect(1.5, 1.5).extrude(0.09375)

# Step 2: Define triangle vertices (right angle at bottom-right corner of the square)
# Square corners: (0,0), (1.5,0), (1.5,1.5), (0,1.5)
# Triangle vertices:
#   A: (1.5, 0) -- bottom-right corner (right angle)
#   B: (1.5 - 1.125, 0) = (0.375, 0) -- along bottom edge leftward
#   C: (1.5, 0 + 1.3125) = (1.5, 1.3125) -- up along right edge
triangle_pts = [
    (1.5, 0),       # right angle at bottom-right
    (0.375, 0),    # left along bottom edge
    (1.5, 1.3125)  # up along right edge
]

# Step 3: Cut the triangle from the bottom-right corner
result = square.cut(
    cq.Workplane("XY")
    .polyline(triangle_pts)
    .close()
    .extrude(0.09375)
)

result.val().exportStl("MCTS_with_CoT.stl")