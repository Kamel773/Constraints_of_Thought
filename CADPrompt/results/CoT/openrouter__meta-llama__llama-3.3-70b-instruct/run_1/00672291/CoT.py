from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").moveTo(0, 0).lineTo(0.75, 0).lineTo(0.75, 0.015).lineTo(0.6, 0.015).lineTo(0.6, 0.165).lineTo(0, 0.165).lineTo(0, 0).close().extrude(0.3)

# Add the top extension
result = result.faces("<Z").workplane().moveTo(0.6, 0).lineTo(0.75, 0).lineTo(0.75, 0.15).lineTo(0.6, 0.15).lineTo(0.6, 0).close().extrude(0.015)

# Save the result to an STL file
result.val().exportStl("L_Bracket.stl")