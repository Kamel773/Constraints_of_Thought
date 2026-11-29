from cadquery import cq

# Step 1: Sketch a regular hexagon with a side length of 1.50001 units on the xy-plane.
hexagon = cq.Workplane("XY").polygon(6, 1.50001)

# Step 2: Extrude the hexagon sketch to a height of 0.409382 units to create the base tier of the object.
base_tier = hexagon.extrude(0.409382)

# Step 3: Sketch a square with side lengths of 0.867904 units on the xy-plane, centered at the same point as the hexagon, and rotate it by 45 degrees to align with the desired orientation.
square = cq.Workplane("XY").rect(0.867904, 0.867904).rotateAboutCenter((0,0,1), 45)

# Step 4: Extrude the rotated square sketch upwards by 0.272921 units to create the upper tier of the object.
upper_tier = square.extrude(0.272921)

# Combine the base and upper tiers to create the final object.
obj = base_tier.union(upper_tier)

# Save the output as an STL file.
obj.val().exportStl("MCTS.stl")