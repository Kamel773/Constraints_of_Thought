import cadquery as cq
base = 0.20312
height = 0.20312
extrude_height = 0.75
triangle_points = [(0, 0), (base, 0), (0, height)]
result = (
    cq.Workplane('XY')
    .polyline(triangle_points)
    .close()
    .extrude(extrude_height)
    .rotate((0, 0, 0), (0, 1, 0), -90)
)
result.val().exportStl("MCTS_with_CoT.stl")