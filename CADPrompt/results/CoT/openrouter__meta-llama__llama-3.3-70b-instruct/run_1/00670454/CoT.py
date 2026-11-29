from cadquery import Assembly

# Create a new CadQuery assembly
assembly = Assembly()

# Create a workplane to draw a sketch
workplane = assembly.workplane()

# Create a sketch of a rectangle with a length of 1.125 units and a width of 1.5 units
rect = workplane.rect(1.125, 1.5)

# Extrude the rectangle to a height of 0.039474 units
obj = rect.extrude(0.039474)

# Add two small holes on the left side of the rectangle
holes = (
    obj
    .faces("<Z").workplane()
    .pushPoints([(0.108553, 098684), (0.108553, 1.5 - 0.098684)])
    .hole(0.059211 / 2)
)

# Save the output as an STL file
holes.val().exportStl("CoT.stl")