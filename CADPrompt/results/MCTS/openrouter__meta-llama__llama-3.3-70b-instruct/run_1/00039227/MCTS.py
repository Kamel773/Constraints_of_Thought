from cadquery import cq

cq = cq

# Step 1: Create a sketch of a circle with a diameter of 1.27949 units to form the base of the cylinder.
result = cq.Workplane("XY").circle(1.27949 / 2).extrude(1)

# Step 3: Create a sketch of a rectangle with a length of 0.787604 units and a width of 0.506095 units, positioned at the center of the cylinder's base.
rect_sketch = cq.Workplane("XY").rect(0.787604 / 2, 0.506095 / 2)

# Step 4: Cut out the rectangular sketch from the center of the cylinder to create the desired empty rectangle.
result = result.cut(rect_sketch.extrude(1.1))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")