from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.125 units by 1.5 units on the X-Y plane to form the base of the object.
result = cq.Workplane("XY").rect(1.125, 1.5)

# Step 2: Extrude the base sketch to a height of 0.06 units to form the 3D rectangular object.
result = result.extrude(0.06)

# Step 3: Sketch a smaller rectangle with dimensions 0.3825 units by 0.7575 units centered on the top face of the base object to define the slot.
slot = cq.Workplane("XY").rect(0.3825, 0.7575).center(1.125, 1.5)

# Extrude the slot sketch to form the slot, ensuring the slot's depth is less than the height of the base object.
slot = slot.extrude(-0.03)

# Cut the slot from the base object.
result = result.cut(slot)

# Save the output as an STL file.
result.val().exportStl("MCTS.stl")