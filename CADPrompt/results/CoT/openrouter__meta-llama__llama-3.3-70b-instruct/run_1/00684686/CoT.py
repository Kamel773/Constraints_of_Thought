from cadquery import cq

# Create a new CadQuery assembly
plate = (cq.Workplane("XY").rect(0.231564, 0.028954).extrude(0.926255))

# Sketch a smaller rectangle inside the original rectangle
hole = (cq.Workplane("XY").rect(0.057886, 0.0072385).translate((0.086839, 0.0108575)).rect(0.12897, 0.479215))

# Position this smaller rectangle at the bottom of the original object
hole = hole.translate((0, 0, -0.926255 + 0.479215 + 0.005463))

# Negatively extrude this smaller rectangle to create a rectangular hole in the original object
result = plate.cut(hole.extrude(-0.926255))

# Adjust the position of the entire part by translating it
result = result.translate((-0.050509, -0.014477, 0.286873))

# Save the output as an STL file
result.val().exportStl("CoT.stl")