from cadquery import cq

# Create a sketch of a rectangle with dimensions 0.982759 units in length and 0.124138 units in width.
result = cq.Workplane("XY").rect(0.982759, 0.124138)

# Extrude the sketch by 0.827586 units to form the 3D object.
result = result.extrude(0.827586)

# Cut out two small rectangles from the bottom left and bottom right corners of the sketch, each with a length of 0.444828 units and the same width as the main rectangle.
result = result.faces("<Z").cut(cq.Workplane("XY").rect(0.444828, 0.124138).translate((0.538465, -0.062069)).extrude(0.827586))
result = result.faces("<Z").cut(cq.Workplane("XY").rect(0.444828, 0.124138).translate((0.538465, -0.186207)).extrude(0.827586))

# Translate the extruded object to center it with respect to its width and adjust its height by 0.077586 units.
result = result.translate((0, 0, 0.077586))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")