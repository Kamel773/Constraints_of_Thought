import cadquery as cq

square_side = 0.32592
extrude_height = 0.023387

p0 = (0, 0)
p1 = (square_side, 0)
p2 = (square_side, square_side)
p3 = (0, square_side)
p4 = (square_side, square_side + square_side)

profile = cq.Workplane("XY").polyline([p0, p1, p2, p4, p3]).close()

result = profile.extrude(extrude_height)

result.val().exportStl("MCTS_with_Const.stl")
