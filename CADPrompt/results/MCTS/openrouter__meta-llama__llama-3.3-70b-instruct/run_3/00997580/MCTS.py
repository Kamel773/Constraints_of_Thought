from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.125 units by 1.5 units on the X-Y plane to form the base of the object.
result = cq.Workplane("XY").rect(1.125, 1.5)

# Step 2: Extrude the base sketch to a height of 0.06 units to form the 3D rectangular object.
result = result.extrude(0.06)

# Step 3: Sketch a rectangle with dimensions 0.3825 units by 0.7575 units centered on the top face of the object to define the slot.
slot_sketch = cq.Workplane("XY").rect(0.3825, 0.7575).center(0.5625, 0.75)

# Step 4: Negatively extrude the slot sketch to a depth of 0.03 units to create the smaller rectangular slot within the object.
result = result.faces("+Z").workplane().moveTo(0.375, 0.375).rect(0.3825, 0.7575).cutBlind(-0.03)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")