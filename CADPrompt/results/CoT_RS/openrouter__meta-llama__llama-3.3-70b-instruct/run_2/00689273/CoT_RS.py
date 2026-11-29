from cadquery import cq

cq = cq
# Create a new CadQuery assembly
result = (cq.Workplane("XY")
           # Create a cylinder
           .circle(0.325804).extrude(0.651607)
           # Add a rectangular block to the cylinder
           .workplane(offset=0.0, centerOption="CenterOfMass")
           .rect(0.201998, 0.839006, forConstruction=True)
           .workplane(offset=0.065161, centerOption="CenterOfMass")
           .rect(0.201998, 0.839006).extrude(0.065161, combine=True)
           )

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")