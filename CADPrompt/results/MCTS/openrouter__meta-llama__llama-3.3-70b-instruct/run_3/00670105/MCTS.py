# Import the necessary library
from cadquery import cq

# Step 1 & 3: Sketch the base shape of the pentagon by creating a rectangle with a height of 0.2727275 units and a length of 0.477273 units,
# and then add a triangle on top with a base length of 0.204545 units.
# First, create the rectangle
rect = cq.Workplane("XY").rect(0.477273, 0.2727275)
# Then, create the triangle
tri = cq.Workplane("XY").moveTo(0.477273/2 - 0.204545/2, 0.2727275).lineTo(0.477273/2 + 0.204545/2, 0.2727275).lineTo(0.477273/2, 0.2727275 + 0.204545).close()
# Combine the two shapes to form the pentagonal shape, and position the triangular face at the top of the rectangular base
pentagon = rect.add(tri)

# Step 2: Extrude the sketched pentagonal shape to a width of 0.75 units to form the pentagonal prism.
# Before extrusion, align the center of the triangular face with the center of the rectangular base to ensure symmetry in the final pentagonal prism
prism = pentagon.extrude(0.75)

# Save the output with.val().exportStl("MCTS.stl")
prism.val().exportStl("MCTS.stl")