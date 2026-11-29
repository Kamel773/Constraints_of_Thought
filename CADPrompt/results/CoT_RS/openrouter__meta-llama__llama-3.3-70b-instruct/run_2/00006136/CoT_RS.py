from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").moveTo(0, 0).lineTo(1.04094, 0).lineTo(0, 0.465517).close().extrude(0.75)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")