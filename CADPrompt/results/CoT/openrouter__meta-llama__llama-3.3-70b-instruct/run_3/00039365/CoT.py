from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY').moveTo(0.6147, 0).lineTo(1.500795, 0).lineTo(0.886095, 0.354438).lineTo(0, 0.354438).close().extrude(0.425326)

# Draw a square inside the extruded parallelogram
square = cq.Workplane('XY').moveTo(0.6147 + (1.500795 - 0.6147 - 0.306589) / 2, 0.354438 / 2 -0.25874 / 2).rect(0.306589,0.25874)

# Negatively extrude the square to create a square-shaped hole
result = result.cut(square.extrude(-0.425326))

# Save the output as an STL file
result.val().exportStl('CoT.stl')