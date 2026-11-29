# Import the cadquery library
from cadquery import cq

# Step 1: Sketch a regular hexagon with a side length of 1.50001 units on the X-Y plane.
hexagon = cq.Workplane("XY").polygon(6, 1.50001)

# Step 2: Extrude the hexagon sketch to a height of 0.409382 units to create the base tier of the object.
base_tier = hexagon.extrude(0.409382)

# Step 3: Draw a smaller square with side lengths of 0.867904 units, centered at the same point as the hexagon, and rotate it by 45 degrees to create the sketch for the upper tier.
square = cq.Workplane("XY").rect(0.867904, 0.867904).rotateAboutCenter(cq.Vector(0,0,1), 45)
upper_tier = square.extrude(0.272921)

# Combine the base and upper tiers
tiers = base_tier.union(upper_tier.translate((0, 0, 0.409382)))

tiers.val().exportStl("MCTS.stl")