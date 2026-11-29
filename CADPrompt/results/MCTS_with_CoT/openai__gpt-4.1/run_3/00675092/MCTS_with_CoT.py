import cadquery as cq
base = 0.75
height = 0.75
thickness = 0.03
triangle = (
    cq.Workplane('YZ')
    .polyline([(0, 0), (base, 0), (0, height), (0, 0)])
    .close()
)
prism = triangle.extrude(thickness)
centered_prism = prism.translate((0, -thickness / 2, 0))
centered_prism.val().exportStl("MCTS_with_CoT.stl")