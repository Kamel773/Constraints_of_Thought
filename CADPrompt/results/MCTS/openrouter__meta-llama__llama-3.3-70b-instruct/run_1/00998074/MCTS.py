from cadquery import cq

# Step 1: Sketch a circle with a diameter of 0.358436 units
thermometer = cq.Workplane("XY").circle(0.358436 / 2).extrude(0.029536)

# Step 2: Sketch a long thin rectangle with a length of 0.192347 units, a width of 0.592709 units, and a height of approximately 4.15 units at the edge of the circle, overlapping by 0.02193 units.
rectangle = cq.Workplane("XY").rect(0.192347, 0.592709).extrude(4.15)

# Position the rectangle at the edge of the circle, overlapping by 0.02193 units
rectangle = rectangle.translate((0, -0.358436 / 2 + 0.02193, 0))

# Step 3: Create a small circular hole with a diameter of 0.052367 units near the top edge of the rectangle, positioned 0.048552 units from the edge of the rectangle.
hole = cq.Workplane("XY").circle(0.052367 / 2).extrude(4.15)

# Position the hole near the top edge of the rectangle, 0.048552 units from the edge of the rectangle
hole = hole.translate((0, 4.15 - 0.048552 - 0.052367 / 2, 0))

# Combine the circle, rectangle, and hole
thermometer = thermometer.union(rectangle).cut(hole)

# Step 4: Extrude the combined sketch of the circle and rectangle with the circular hole to a depth of 0.029536 units to create the 3D thermometer object.
result = thermometer.val().exportStl("MCTS.stl")