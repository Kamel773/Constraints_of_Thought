from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").moveTo(0,0.09375).lineTo(0.15,0.09375).lineTo(0.15, -0.09375).lineTo(0, -0.09375).close().extrude(0.75)

# Save the result as an STL file
result.val().exportStl("CoT.stl")