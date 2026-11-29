from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").moveTo(0, -0.475745).lineTo(0.475745, -0.15482).lineTo(-0.475745, -0.15482).close().extrude(0.11183)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")