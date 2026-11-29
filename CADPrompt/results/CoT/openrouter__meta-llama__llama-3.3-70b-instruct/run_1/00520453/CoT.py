from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").moveTo(0, -0.47574).lineTo(0.47574, 0).lineTo(-0.47574, 0).close().extrude(0.11183)

# Save the output with .val().exportStl("CoT.stl")
result.val().exportStl("CoT.stl")