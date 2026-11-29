from cadquery import cq

cq = cq
# Create a new CadQuery assembly
result = (cq.Workplane("XY")
           # Create a hollow cylinder with the given dimensions
           .circle(0.85714 /2).extrude(0.75)
           # Create a hole in the cylinder
           - cq.Workplane("XY")
             .circle(0.535714 /2).extrude(0.75))
# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")