import cadquery as cq
base = 1.04094
height = 0.465517
thickness = 0.75
triangle = (
    cq.Workplane("XY")
    .polyline([(0, 0), (base, 0), (0, height), (0, 0)])
    .close()
    .extrude(thickness)
)
triangle.val().exportStl("MCTS_with_CoT.stl")