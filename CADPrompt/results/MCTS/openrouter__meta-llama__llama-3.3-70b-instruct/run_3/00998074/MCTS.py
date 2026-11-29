from cadquery import cq

# Step 1: Sketch a circle with a diameter of 0.358436 units
thermometer = cq.Workplane("XY").circle(0.358436 / 2).extrude(0.029536)

# Step 2: Sketch a long thin rectangle with a length of 0.192347 units, a width of 0.592709 units, and a height of approximately 4.15 units at the edge of the circle, overlapping by 0.02193 units.
rectangle = cq.Workplane("XY").rect(0.192347, 0.592709).extrude(4.15)

# Step 3: Create a small circular hole with a diameter of 0.052367 units near the top edge of the rectangle, positioned 0.048552 units from the edge of the rectangle.
hole = cq.Workplane("XY").circle(0.052367 / 2).extrude(4.15)

# Combine the sketches
combined_sketch = thermometer.union(rectangle)
result = combined_sketch.cut(hole)

# Step 4: Extrude the combined sketch of the circle, rectangle, and circular hole to a depth of 0.029536 units to create the 3D thermometer object.
result.val().exportStl("MCTS.stl")