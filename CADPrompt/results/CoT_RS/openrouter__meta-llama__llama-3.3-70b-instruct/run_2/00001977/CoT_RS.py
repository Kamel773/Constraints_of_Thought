from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.20312, 0.20312).extrude(0.75).rotate((0,1,0), (0,0,0), -90)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")