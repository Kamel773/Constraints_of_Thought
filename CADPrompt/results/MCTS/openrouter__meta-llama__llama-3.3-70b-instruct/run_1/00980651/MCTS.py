from cadquery import cq

# Sketch a hexagon with 6 sides and a side length of 1.47802 units on the X-Y plane.
hexagon = cq.Workplane("XY").polygon(6, 1.47802)

# Extrude the hexagon sketch to a height of 0.5 units to create the base shape.
base_shape = hexagon.extrude(0.5)

# Create a cylinder with a diameter of 1.2 units and a height of 0.25 units, and position it on top of the hexagon base, centered and aligned with the hexagon's vertical axis.
cylinder = cq.Workplane("XY").circle(0.6).extrude(0.25)

# Cut the cylinder to half the height of the hexagon to ensure proper alignment and fit.
# Since we want the cylinder to be half the height of the hexagon, we don't need to cut it as it's already smaller
# Combine the base shape and the cylinder
result = base_shape.union(cylinder.translate((0, 0, 0.5 - 0.25/2)))

# Save the result as an STL file
result.val().exportStl("MCTS.stl")