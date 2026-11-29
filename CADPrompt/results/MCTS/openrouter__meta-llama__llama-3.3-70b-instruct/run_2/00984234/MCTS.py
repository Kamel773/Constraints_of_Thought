from cadquery import cq

# Create a sketch of a rectangle with dimensions 0.982759 units in length and 0.124138 units in width.
result = cq.Workplane("XY").rect(0.982759, 0.124138)

# Extrude the sketch by 0.827586 units to form the 3D object.
result = result.extrude(0.827586)

# Cut out two small rectangles from the bottom left and bottom right corners of the sketch,
# each with a length of 0.444828 units and the same width as the main rectangle.
result = result.faces("<Z").workplane().rect(0.444828, 0.124138).cutThruAll()
result = result.faces("<Z").workplane().rect(0.444828, 0.124138).translate((0.538931, 0)).cutThruAll()

# Translate the 3D object to adjust its position, centering it with respect to its width and adjusting its height by 0.077586 units.
result = result.translate((0, 0, 0.077586))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")