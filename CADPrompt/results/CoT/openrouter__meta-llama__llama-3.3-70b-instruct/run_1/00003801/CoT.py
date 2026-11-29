from cadquery import cq

# Create the outer cylinder
outer_cylinder = cq.Workplane("XY").circle(1.5 / 2).extrude(0.09494)

# Create the inner cylinder for the hole
inner_cylinder = cq.Workplane("XY").circle(0.93038 / 2).extrude(0.09494)

# Subtract the inner cylinder from the outer cylinder to create the hole
result = outer_cylinder - inner_cylinder

# Save the result as an STL file
result.val().exportStl("CoT.stl")