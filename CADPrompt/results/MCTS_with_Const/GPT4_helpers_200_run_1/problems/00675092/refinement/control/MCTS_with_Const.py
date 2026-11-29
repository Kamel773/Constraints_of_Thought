import cadquery as cq
triangle_points = [(0, 0), (0.75, 0), (0, 0.75)]
wp = cq.Workplane("XZ").polyline(triangle_points).close()
prism = wp.extrude(0.03)
result = prism.translate((0, -0.015, 0))
result.val().exportStl("MCTS_with_Const.stl")