import cadquery as cq
square = cq.Workplane('XY').rect(1.5, 1.5)
solid = square.extrude(0.1125)
result = solid.faces('>Z').workplane(centerOption='CenterOfMass').hole(0.15)
result.val().exportStl("MCTS_with_Const.stl")