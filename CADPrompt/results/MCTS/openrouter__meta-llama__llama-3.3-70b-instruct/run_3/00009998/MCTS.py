from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.333333 units and a width of 0.066667 units on the X-Y plane.
rect_sketch = cq.Workplane("XY").rect(0.333333, 0.066667)

# Step 2: Extrude the sketched rectangle to a height of 0.083333 units to create the base of the object.
rect_extrude = rect_sketch.extrude(0.083333)

# Step 3: Create a cylinder with a radius of 0.022222 units and a height of 0.666667 units, positioning it on one side of the extruded rectangle, close to the edge and protruding from the top surface.
cyl = cq.Workplane("XY").circle(0.022222).extrude(0.666667)
assembly = rect_extrude.union(cyl.translate((0.333333/2 - 0.022222 - 0.01, 0, 0.083333)))

# Save the output with .val().exportStl("MCTS.stl")
assembly.val().exportStl("MCTS.stl")