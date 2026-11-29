from cadquery import cq

# Create a new CadQuery assembly
triangle = cq.Workplane("XY").moveTo(-0.075378, 0).lineTo(0.075378, 0).lineTo(0, 1.5).close().extrude(0.188445)

# Save the result as an STL file
result = triangle.val().exportStl("CoT.stl")