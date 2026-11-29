from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY').circle(0.75).extrude(0.381001)

# Create a hole through the cylinder
result = result.faces('>Z').workplane().hole(0.030099)

# Save the result to an STL file
result.val().exportStl("CoT.stl")