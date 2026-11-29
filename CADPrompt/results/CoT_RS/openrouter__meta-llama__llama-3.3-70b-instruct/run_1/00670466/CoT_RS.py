from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").moveTo(0, -0.075378).lineTo(0.150756, -0.075378).lineTo(0.075378, 1.5).close().extrude(0.188445)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")