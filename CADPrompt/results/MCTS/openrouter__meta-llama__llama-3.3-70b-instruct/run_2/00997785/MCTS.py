from cadquery import cq

# Step 1: Sketch a regular hexagon with a side length of 1.50001 units on the X-Y plane.
hexagon = cq.Workplane("XY").polygon(6, 1.50001)

# Step 2: Extrude the hexagon sketch upwards to a height of 0.409382 units to create the base tier of the object.
base_tier = hexagon.extrude(0.409382)

# Step 3: Sketch a square with side lengths of 0.867904 units on the X-Y plane, centered at the same point as the hexagon, and rotate it by 45 degrees relative to the hexagon's edges.
square = cq.Workplane("XY").rect(0.867904, 0.867904).rotate(cq.Vector(1, 0, 0), cq.Vector(0, 0, 0), 45)

# Extrude the square sketch upwards to create the top tier of the object.
top_tier = square.extrude(0.272921)

# Combine the base and top tiers to create the final object.
object = base_tier.union(top_tier)

# Save the object as an STL file.
object.val().exportStl("MCTS.stl")