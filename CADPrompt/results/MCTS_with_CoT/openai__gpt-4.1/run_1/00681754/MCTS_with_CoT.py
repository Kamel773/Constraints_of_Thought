import cadquery as cq
block_length = 1.09115
block_width = 1.5
block_height = 0.361568
cyl_diameter = 0.427203
cyl_height = 0.271176
result = cq.Workplane('XY').rect(block_length, block_width).extrude(block_height)
top_face = result.faces('>Z').workplane(centerOption='CenterOfBoundBox')
result = top_face.circle(cyl_diameter / 2).extrude(cyl_height)
result.val().exportStl("MCTS_with_CoT.stl")