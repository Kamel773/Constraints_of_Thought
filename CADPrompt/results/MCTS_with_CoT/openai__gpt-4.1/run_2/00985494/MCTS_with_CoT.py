import cadquery as cq
base_length = 0.495408
top_length = 0.148743
height = 0.233091
width = 0.744939
base_half = base_length / 2
top_half = top_length / 2
h_half = height / 2
points = [
    (-base_half, -h_half),
    (base_half, -h_half),
    (top_half, h_half),
    (-top_half, h_half)
]
trapezium = cq.Workplane("XY").polyline(points).close()
prism = trapezium.extrude(width, both=True)
prism.val().exportStl("MCTS_with_CoT.stl")