import cadquery as cq
block_length = 0.990099
block_width = 0.415842
block_height = 0.990099
d_hole = 0.471867
pipe_outer_d = 0.517113
pipe_height = 0.334158
trans_vec = (0, -0.207921, 0.025308)
result = cq.Workplane('XY').box(block_length, block_width, block_height)
result = result.faces('+Z').workplane(centerOption='CenterOfBoundBox').circle(d_hole / 2).cutBlind(-block_height)
result = result.faces('+Z').workplane(centerOption='CenterOfBoundBox').circle(pipe_outer_d / 2).circle(d_hole / 2).extrude(pipe_height)
result = result.translate(trans_vec)
result.val().exportStl("MCTS_with_Const.stl")
