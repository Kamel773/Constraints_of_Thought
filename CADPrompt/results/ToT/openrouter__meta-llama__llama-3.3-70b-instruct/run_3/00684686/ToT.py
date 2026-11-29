from cadquery import Assembly, Plane, Sketch, Workplane

# Create the main rectangular plate
plate = Workplane().rect(0.231564, 0.028954).extrude(0.926255)

# Create a smaller rectangular hole
hole = (Workplane()
       .rect(0.057886, 0.0072385)  # Adjusted dimensions to be approximately 1/4th the size of the first rectangle
       .translate((0, 0, 0.005463))  # Position at the bottom with a small space
       .extrude(-0.479215, combine=False))  # Negatively extrude to create a hole

# Subtract the hole from the plate
result = plate.cut(hole)

# Translate the entire part to the desired position
result = result.translate((-0.050509, -0.014477, 0.286873))

# Export the result as an STL file
result.val().exportStl("ToT.stl")