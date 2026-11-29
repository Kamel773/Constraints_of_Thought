from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.231564, 0.028954).extrude(0.926255)

# Sketch a smaller rectangle inside the original rectangle
result = result.faces("<Z").workplane().rect(0.057785, 0.0072385).cutThruAll()

# Position the smaller rectangle at the bottom of the original object
result = result.translate((0, 0, 0.005463))

# Adjust the position of the entire part
result = result.translate((-0.050509, -0.014477, 0.286873))

# Save the output as an STL file
result.val().exportStl("CoT.stl")