import cadquery as cq
length = 1.09115
width = 1.5
height = 0.361568
cyl_diameter = 0.427203
cyl_height = 0.271176
result = cq.Workplane('XY').rect(length, width).extrude(height)
top_face = result.faces('>Z').workplane(centerOption='CenterOfBoundBox')
result = top_face.circle(cyl_diameter/2).extrude(cyl_height)
result.val().exportStl('MCTS_with_CoT.stl')