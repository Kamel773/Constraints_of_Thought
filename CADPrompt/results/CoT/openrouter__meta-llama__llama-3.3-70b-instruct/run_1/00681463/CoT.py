from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(1.5, 4152).extrude(0.720946)

# Fillet the edges along the length
result = result.fillet(0.077855)

# Save the output as an STL file
result.val().exportStl("CoT.stl")