from cadquery import cq

# Create the outer cylinder
result = (cq.Workplane('XY').circle(0.251911).extrude(0.75))

# Create the inner cylinder to form the hollow space
inner_cylinder = (cq.Workplane('XY').circle(0.213158).extrude(-0.710526))

# Subtract the inner cylinder from the outer cylinder to create the hollow space
result = result.cut(inner_cylinder)

# Create the horizontal cylindrical rod
rod = (cq.Workplane('XY').circle(0.029605).extrude(0.631579).translate((0, 0, 0.75 - 0.049342)))

# Combine the cylinder and the rod
result = result.union(rod)

# Save the result as an STL file
result.val().exportStl("CoT.stl")