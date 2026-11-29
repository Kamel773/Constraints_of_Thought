from cadquery import Assembly, Plane, Sketch, Workplane

# Step 1: Sketch a rectangle with a length of 0.9375 units and a width of 1.5 units to form the base of the 3D object.
rect_sketch = Sketch().rect(0.9375, 1.5)

# Step 2: Extrude the rectangular base sketch to a height of 0.375 units to form the base block of the 3D object.
base_block = Workplane().add(rect_sketch).extrude(0.375)

# Step 3: Create an L-shaped sketch with one arm having a length of 0.234375 units and a height of 0.328125 units, and the other arm having a length of 0.9375 units, and position it on top of the rectangular base, aligning with one of its corners.
L_sketch = Workplane('XY').moveTo(0, 0).line(0.234375, 0).line(0, 0.328125).line(0.703125, 0).close()

# Step 4: Extrude the L-shaped sketch upwards to create an L-shaped block on top of the rectangular block and then translate the entire structure vertically by half the height of the base block to center it.
L_block = L_sketch.extrude(0.375)
result = base_block.union(L_block).translate((0, 0, -0.375/2))
result.val().exportStl("MCTS.stl")