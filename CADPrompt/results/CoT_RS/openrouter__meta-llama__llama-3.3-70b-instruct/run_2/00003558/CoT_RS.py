from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.59437, 0.44577).extrude(0.37148)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")