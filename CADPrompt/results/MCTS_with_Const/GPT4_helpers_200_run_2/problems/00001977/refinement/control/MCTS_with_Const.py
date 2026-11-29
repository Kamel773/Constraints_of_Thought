import cadquery as cq
triangle = cq.Workplane("XY").polyline([(0, 0), (0.20312, 0), (0, 0.20312)]).close()
solid = triangle.extrude(0.75)
result = solid.rotate((0, 0, 0), (0, 1, 0), -90)
result.val().exportStl("MCTS_with_Const.stl")