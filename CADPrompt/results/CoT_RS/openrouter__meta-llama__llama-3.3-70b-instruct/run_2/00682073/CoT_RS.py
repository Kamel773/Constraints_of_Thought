from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.75)

# Create a cutout in the middle of the block
result = result.faces("+Z").workplane().rect(0.25, 0.5).cutThruAll()

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")