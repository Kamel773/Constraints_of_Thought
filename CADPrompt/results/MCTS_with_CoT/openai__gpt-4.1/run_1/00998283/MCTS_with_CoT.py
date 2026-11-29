import cadquery as cq
base_length = 0.3
top_length = 0.225
height = 0.1875
extrude_length = 0.75
base_half = base_length / 2.0
top_half = top_length / 2.0
height_half = height / 2.0
pts = [
    (-base_half, -height_half),
    (base_half, -height_half),
    (top_half, height_half),
    (-top_half, height_half)
]
profile = cq.Workplane("XY").polyline(pts).close()
prism = profile.extrude(extrude_length)
prism = prism.translate((0, 0, -extrude_length/2))
prism.val().exportStl("MCTS_with_CoT.stl")