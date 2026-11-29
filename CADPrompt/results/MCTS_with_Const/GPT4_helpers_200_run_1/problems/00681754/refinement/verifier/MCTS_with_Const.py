import cadquery as cq

# Dimensions
length = 1.09115
width = 1.5
height = 0.361568
cyl_dia = 0.427203
cyl_height = 0.271176

# Create the rectangular block
result = cq.Workplane("XY").box(length, width, height)

# Add the cylinder to the center of the top face (top face is at Z=+height/2)
result = result.faces("+Z").workplane(centerOption='CenterOfMass').circle(cyl_dia/2).extrude(cyl_height)

result.val().exportStl("MCTS_with_Const.stl")
