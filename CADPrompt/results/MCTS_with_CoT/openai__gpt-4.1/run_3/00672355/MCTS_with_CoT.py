import cadquery as cq
# Step 1: Draw base circle
diameter = 0.95
cylinder_height = 0.475
rect_width = 0.76
rect_length = 0.7
rect_height = 0.0275
rect_extrude = 0.2375

# Create the base cylinder
cyl = cq.Workplane("XY").circle(diameter/2).extrude(cylinder_height)

# On the top face, draw and extrude the rectangle
result = cyl.faces("+Z").workplane(centerOption="CenterOfMass").rect(rect_width, rect_length).extrude(rect_extrude)

result.val().exportStl("MCTS_with_CoT.stl")