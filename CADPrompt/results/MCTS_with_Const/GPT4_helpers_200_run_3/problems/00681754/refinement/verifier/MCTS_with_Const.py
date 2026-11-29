import cadquery as cq
length = 1.09115
width = 1.5
height = 0.361568
cyl_diameter = 0.427203
cyl_height = 0.271176
result = cq.Workplane("XY").box(length, width, height)
result = result.faces("+Z").workplane(centerOption="CenterOfBoundBox").circle(cyl_diameter/2).extrude(cyl_height)
result.val().exportStl("MCTS_with_Const.stl")