import cadquery as cq
# Create base square
square = cq.Workplane('XY').rect(1.5, 1.5).extrude(0.09375)
# Define triangle points with right angle at bottom-right (0.75,-0.75)
tri_pts = [
    (0.75, -0.75),  # bottom-right corner
    (0.75 - 1.125, -0.75),  # move left along bottom edge
    (0.75, -0.75 + 1.3125)  # move up along right edge
]
# Cut triangle from bottom-right corner
result = square.faces('>Z').workplane().polyline(tri_pts).close().cutBlind(-0.09375)
result.val().exportStl("MCTS_with_CoT.stl")