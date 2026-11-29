from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.875, 0.15).fillet(0.25, "<-X").extrude(1.5)

# Create two small holes
result = (result.faces("<Z").workplane().moveTo(-0.875/2 + 0.25 + 0.3/2 + 0.05, 0.15/2 - 0.3/2 - 0.05).hole(0.3)
        .moveTo(-0.875/2 + 0.25 + 0.3/2 + 0.05 + 0.3, 0.15/2 - 0.3/2 - 0.05).hole(0.3))

# Save the result to an STL file
result.val().exportStl("CoT.stl")