import cadquery as cq
# Define triangle points in ZX (X=base, Z=height), all at Y=0
base = 0.75
height = 0.75
thickness = 0.03
triangle_pts = [(0, 0), (base, 0), (0, height)]
# Work on YZ plane, so ZX in 3D; use 'YZ' plane, which is X=0, Z up, Y right
triangle = cq.Workplane('YZ').polyline(triangle_pts).close().extrude(thickness, both=False)
# Center along Y: thickness is along Y axis, so shift by -thickness/2
result = triangle.translate((0, -thickness/2, 0))
result.val().exportStl("MCTS_with_Const.stl")