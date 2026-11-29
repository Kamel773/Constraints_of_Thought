from cadquery import cq

# Step 1: Sketch a rectangle with dimensions of length 1.09115 units and width 1.5 units on the XY plane.
rect_sketch = cq.Workplane("XY").rect(1.09115, 1.5)

# Step 2: Extrude the sketched rectangle upwards by 0.361568 units to form the rectangular block.
block = rect_sketch.extrude(0.361568)

# Step 3: Sketch a circle with a diameter of 0.427203 units at the center of the top face of the rectangular block.
circle_sketch = cq.Workplane("XY").circle(0.427203 / 2).translate((1.09115 / 2, 1.5 / 2))

# Step 4: Extrude the sketched circle upwards by 0.271176 units to form the cylinder on top of the rectangular block.
cylinder = circle_sketch.extrude(0.271176)

# Combine the block and cylinder
result = block.union(cylinder)

# Save the result as an STL file
result.val().exportStl("MCTS.stl")