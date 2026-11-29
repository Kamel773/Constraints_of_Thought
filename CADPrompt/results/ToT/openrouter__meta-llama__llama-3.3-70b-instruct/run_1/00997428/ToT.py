from cadquery import cq

cq = cq

# Create the outer cylinder
result = (cq.Workplane("XY").circle(0.251911, forConstruction=False).extrude(0.75))

# Create the hollow space
result = (result.faces("<Z").workplane().circle(0.213158, forConstruction=False).extrude(-0.710526))

# Create the horizontal cylindrical rod
rod = (cq.Workplane("XY").center(0, 0).circle(0.029605, forConstruction=False).extrude(0.631579).translate((0, 0, 0.75 - 0.049342)))

# Combine the cylinder and the rod
result = result.union(rod)

# Export the result as an STL file
result.val().exportStl("ToT.stl")