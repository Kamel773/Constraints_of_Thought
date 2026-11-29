from cadquery import Assembly, Workplane

# Create a new CadQuery assembly
assemb = Assembly()

# Sketch a long rectangle and extrude it to a height
rect = Workplane('XY').rect(0.647727, 0.051136).extrude(0.025568)

# Sketch two small squares and extrude them to 1/3 of the rectangle's height
square_length = 0.040483
square_width = 0.051136
square_height = 0.008523
square1 = Workplane('XY').rect(square_length, square_width).extrude(square_height)

# Position the squares symmetrically on the center of the rectangle's shorter edges
assemb.add(rect)
assemb.add(square1.translate((0.647727/2 - square_length/2, 0, 0.025568 - square_height)))
assemb.add(square1.translate((-(0.647727/2 - square_length/2), 0, 0.025568 - square_height)))

# Save the output as an STL file
assemb.val().exportStl("CoT.stl")