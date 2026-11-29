from cadquery import cq

# Create a new CadQuery assembly
outer_cylinder = cq.Workplane("XY").circle(0.75).extrude(0.01463)
# Create the inner cylinder
inner_cylinder = cq.Workplane("XY").circle(0.72616).extrude(0.01463)
# Subtract the inner cylinder from the outer cylinder to create the ring
ring = outer_cylinder.cut(inner_cylinder)
# Save the ring as an STL file
ring.val().exportStl("CoT.stl")