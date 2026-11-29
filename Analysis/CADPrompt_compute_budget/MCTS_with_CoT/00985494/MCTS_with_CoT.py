import cadquery as cq

bottom_length = 0.495408
top_length = 0.148743
height = 0.233091
width = 0.744939

half_height = height / 2
bottom_half = bottom_length / 2
top_half = top_length / 2

top_y = half_height
bottom_y = -half_height
points = [
    (-bottom_half, bottom_y),
    (bottom_half, bottom_y),
    (top_half, top_y),
    (-top_half, top_y)
]

result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(width, both=True)
)

result.val().exportStl("MCTS_with_CoT.stl")