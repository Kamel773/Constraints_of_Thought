import cadquery as cq
# Triangle dimensions
base = 0.75
height = 0.75
thickness = 0.03
# Draw right triangle in ZX plane (Workplane 'YZ')
triangle = (
    cq.Workplane('YZ')
    .polyline([(0, 0), (base, 0), (0, height), (0, 0)])
    .close()
)
# Extrude in Y direction
prism = triangle.extrude(thickness)
# Center the prism along Y-axis
centered = prism.translate((0, -thickness/2, 0))
result = centered
result.val().exportStl("MCTS_with_Const.stl")