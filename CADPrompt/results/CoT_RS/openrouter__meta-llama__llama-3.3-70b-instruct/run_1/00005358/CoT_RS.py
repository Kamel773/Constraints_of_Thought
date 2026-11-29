from cadquery import cq

# Create a new CadQuery assembly
ring = cq.Workplane("XY").circle(0.75).extrude(0.01463)
ring = ring.faces("<Z").circle(0.72616).extrude(-0.01463)
result = ring.val().exportStl("CoT_RS.stl")