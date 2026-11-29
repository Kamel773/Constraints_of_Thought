import cadquery as cq
base_length = 1.5
base_width = 1.5
base_height = 0.023438
margin = 0.05625
small_length = base_length - 2 * margin
small_width = base_width - 2 * margin
small_height = 0.023438
result = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)
result = result.faces('>Z').workplane(centerOption='CenterOfMass').rect(small_length, small_width).extrude(small_height)
result.val().exportStl("MCTS_with_Const.stl")