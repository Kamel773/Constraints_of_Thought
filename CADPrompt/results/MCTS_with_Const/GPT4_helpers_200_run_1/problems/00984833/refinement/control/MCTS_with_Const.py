import cadquery as cq
base_length = 0.475652
base_width = 0.049547
base_height = 0.317101
upper_length = 0.475652
upper_width = 0.198188
upper_height = 0.317101
result = cq.Workplane('XY').box(base_length, base_width, base_height)
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').box(upper_length, upper_width, upper_height)
result.val().exportStl("MCTS_with_Const.stl")