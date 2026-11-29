import cadquery as cq
result = (cq.Workplane('XY').rect(0.083333, 0.475).extrude(0.475).edges('|X').fillet(0.025).faces('>Z').wires().toPending().extrude(-0.475 + 0.025))
hole = (cq.Workplane('XY').circle(0.06875).extrude(0.475))
result = result.cut(hole)
result.val().exportStl("MCTS_with_Const.stl")