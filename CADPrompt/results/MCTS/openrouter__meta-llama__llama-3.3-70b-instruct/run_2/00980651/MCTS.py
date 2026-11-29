from cadquery import cq

# Step 1: Sketch a hexagon with 6 sides and a side length of 1.47802 units on the X-Y plane.
hexagon = cq.Workplane("XY").polygon(6, 1.47802)

# Step 2: Extrude the hexagon sketch to a height of 0.5 units to create the base shape.
base_shape = hexagon.extrude(0.5)

# Step 3: Create a cylinder with a diameter of 1.2 units and a height of 0.25 units, and position it on top of the hexagon base,
# ensuring the cylinder's height is half the height of the hexagon.
cylinder = cq.Workplane("XY").circle(0.6).extrude(0.25)

# Combine the base shape and the cylinder, positioning the cylinder on top of the hexagon base
result = base_shape.union(cylinder.translate((0, 0, 0.5 - 0.25 / 2)))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")