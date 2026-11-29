from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").circle(0.428571 /2).extrude(0.75)

# Create the outer cylinder
outer_cylinder = result.faces("<Z").fillet(0.01).edges().chamfer(0.01, 0.01)

# Create the inner hole
inner_hole = cq.Workplane("XY").circle(0.267857 /2).extrude(0.75)

# Subtract the inner hole from the outer cylinder to create the hollow cylinder
hollow_cylinder = result - inner_hole

# Save the hollow cylinder as an STL file
hollow_cylinder.val().exportStl("CoT_RS.stl")