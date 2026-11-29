from cadquery import cq

# Create a cylinder with the specified outer diameter and height
outer_cylinder = cq.Workplane("XY").circle(0.85714/2).extrude(0.75)

# Create a cylindrical hole with the specified inner diameter and height
inner_cylinder = cq.Workplane("XY").circle(0.535714/2).extrude(0.75)

# Subtract the inner cylinder from the outer cylinder to create a hollow cylinder
hollow_cylinder = outer_cylinder.cut(inner_cylinder)

# Save the hollow cylinder as an STL file
hollow_cylinder.val().exportStl("Const.stl")