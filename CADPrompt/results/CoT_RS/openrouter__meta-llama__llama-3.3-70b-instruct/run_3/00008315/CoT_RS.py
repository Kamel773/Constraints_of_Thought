from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.75, 0.0075).extrude(0.075).translate((0, 0, 0.0375))
result = result.val().exportStl("CoT_RS.stl")