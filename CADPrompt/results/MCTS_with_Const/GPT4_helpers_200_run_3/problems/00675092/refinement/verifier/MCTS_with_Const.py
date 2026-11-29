import cadquery as cq
base = 0.75
height = 0.75
thickness = 0.03
triangle_pts = [(0, 0), (base, 0), (0, height)]
triangle = cq.Workplane('YZ').polyline(triangle_pts).close().extrude(thickness)
result = triangle.translate((0, -thickness/2, 0))
result.val().exportStl("MCTS_with_Const.stl")