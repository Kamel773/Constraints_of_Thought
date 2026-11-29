from cadquery import cq

# Create a new CadQuery assembly
ring = cq.Workplane("XY").circle(1.5 / 2).extrude(0.01463)

# Create a hole in the ring
ring = ring.faces("+Z").workplane().circle(1.45232 / 2).cutThruAll()

# Save the output as an STL file
ring.val().exportStl("CoT_RS.stl")