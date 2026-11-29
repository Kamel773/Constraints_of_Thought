from cadquery import cq

# Create a new CadQuery assembly
plate = cq.Workplane("XY").moveTo(0.3140515 + 0.009237, 0.3610005).lineTo(0.3140515 + 0.009237 - 0.1200785, 0).lineTo(-0.3140515 + 0.009237 - 0.1200785, 0).lineTo(-0.3140515 + 0.009237, 0.3610005).close().extrude(0.011084).translate((-0.018474, 0, 0))

# Save the plate as an STL file
plate.val().exportStl("CoT_RS.stl")