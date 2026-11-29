import cadquery as cq
base = 0.20312
height = 0.20312
extrude_height = 0.75
triangle = (
    cq.Workplane("XY")
    .polyline([(0, 0), (base, 0), (0, height), (0, 0)])
    .close()
    .extrude(extrude_height)
)
rotated = triangle.rotate((0, 1, 0), (0, 0, 0), -90)
rotated.val().exportStl("MCTS_with_CoT.stl")