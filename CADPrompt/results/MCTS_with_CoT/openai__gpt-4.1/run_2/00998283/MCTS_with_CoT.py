import cadquery as cq
base = 0.3
top = 0.225
height = 0.1875
length = 0.75
base_half = base / 2
top_half = top / 2
height_half = height / 2
points = [
    (-base_half, -height_half),
    (base_half, -height_half),
    (top_half, height_half),
    (-top_half, height_half)
]
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(length)
)
result.val().exportStl("MCTS_with_CoT.stl")