import cadquery as cq
length = 0.375
width = 0.11438
height = 0.75
half_length = length / 2
half_width = width / 2
# Rhombus vertices: all sides equal, width is vertical distance (distance between top and bottom points)
points = [
    (0, width/2),
    (length/2, 0),
    (0, -width/2),
    (-length/2, 0)
]
result = cq.Workplane('XY').polyline(points).close().extrude(height)
result.val().exportStl("MCTS_with_Const.stl")
