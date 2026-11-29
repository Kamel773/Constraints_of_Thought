from cadquery import cq

# Create the outer cylinder
outer_cylinder = (cq.Workplane('XY').circle(0.251911).extrude(0.75))

# Create the inner cylinder for hollow space
inner_cylinder = (cq.Workplane('XY').circle(0.213158).extrude(-0.710526))

# Create the hollow cylindrical object
hollow_cylinder = outer_cylinder.cut(inner_cylinder)

# Create the horizontal cylindrical rod
rod = (cq.Workplane('XY').circle(0.029605).extrude(0.631579).translate((0, 0, 0.700658)))

# Create the final object by cutting the rod through the hollow cylinder
final_object = hollow_cylinder.cut(rod)

# Save the output as an STL file
final_object.val().exportStl("CoT.stl")