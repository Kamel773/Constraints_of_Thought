import cadquery as cq
# Parameters
square_size = 1.5
extrude_height = 0.09375
triangle_base = 1.125
triangle_height = 1.3125
# Create the base square
result = cq.Workplane('XY').rect(square_size, square_size).extrude(extrude_height)
# Define the triangle's corner points at the bottom-right corner
# Square spans from (0,0) to (1.5,1.5). Bottom-right is (1.5,0)
triangle_pts = [
    (square_size, 0),  # Bottom-right (right angle)
    (square_size - triangle_base, 0),  # Along bottom edge
    (square_size, triangle_height)  # Along right edge
]
# Cut the triangle from the bottom-right corner
result = result.faces('>Z').workplane(origin=(0,0,0)).polyline(triangle_pts).close().cutBlind(-extrude_height)
result.val().exportStl("MCTS_with_Const.stl")