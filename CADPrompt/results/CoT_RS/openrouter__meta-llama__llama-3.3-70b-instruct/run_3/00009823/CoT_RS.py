from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").polygon(6, 1.5).extrude(0.016238)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")