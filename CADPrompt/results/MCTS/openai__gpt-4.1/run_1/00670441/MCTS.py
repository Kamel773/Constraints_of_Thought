import cadquery as cq
import math

# Parameters
num_sides = 8
side_length = 1.00328
extrude_height = 0.271665
rot_z = 22.4  # degrees
rot_x = -90  # degrees
translate_vec = (-0.176576, 0, 0.286546)

# Calculate the radius of the circumscribed circle for the regular octagon
radius = side_length / (2 * math.sin(math.pi / num_sides))

# 1. Sketch a regular octagon with each side measuring 1.00328 units on the XY plane
result = (
    cq.Workplane("XY")
    .polygon(num_sides, 2 * radius)
)

# 2. Extrude the octagon sketch to a height of 0.271665 units
result = result.extrude(extrude_height)

# 3. Rotate the extruded octagon 22.4 degrees around the Z-axis and then -90 degrees around the X-axis
# (rotation order: Z then X)
result = result.rotate((0, 0, 0), (0, 0, 1), rot_z)
result = result.rotate((0, 0, 0), (1, 0, 0), rot_x)

# 4. Translate to the given position
result = result.translate(translate_vec)

# Export to STL
result.val().exportStl("MCTS.stl")