from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(1.05964, 0.56859).extrude(0.26362)

# Cut out a smaller rectangular prism from the right side of the original shape
result = result.faces(">Z").workplane().moveTo(1.05964 -0.206758, 0).rect(0.206758, 0.56859).cutThruAll()

# Save the output as an STL file
result.val().exportStl("CoT_RS.stl")