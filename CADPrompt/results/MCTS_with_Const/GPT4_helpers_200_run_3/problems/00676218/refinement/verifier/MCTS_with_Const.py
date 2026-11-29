import cadquery as cq
base_length = 1.5
base_height = 0.023438
top_margin = 0.05625
top_length = base_length - 2 * top_margin
result = cq.Workplane('XY').rect(base_length, base_length).extrude(base_height)
result = result.faces('>Z').workplane().rect(top_length, top_length).extrude(base_height)
result.val().exportStl("MCTS_with_Const.stl")