import cadquery as cq
length = 1.09115
width = 1.5
height = 0.361568
cyl_diameter = 0.427203
cyl_height = 0.271176
# Create the rectangular block
result = cq.Workplane("XY").box(length, width, height)
# On the top face (Z = +height/2), sketch the circle and extrude upwards
result = result.workplane(origin=(0, 0, height/2)).circle(cyl_diameter/2).extrude(cyl_height)
result.val().exportStl("MCTS_with_Const.stl")
