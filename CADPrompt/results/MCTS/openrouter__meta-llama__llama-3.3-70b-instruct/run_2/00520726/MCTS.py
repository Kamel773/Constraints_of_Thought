from cadquery import Assembly, Color
from cadquery import cq

# Step 1: Sketch a rectangle with a length of0.5 units and a width of 0.5units on the X-Y plane to serve as the base of the model.
rect = cq.Workplane("XY").rect(0.5, 0.5)

# Step 2: Extrude the sketched rectangle to a height of 0.633333 units to create the rectangular block.
block = rect.extrude(0.633333)

# Step 3: Create a cylinder with a height of 0.116667 units and a diameter of 0.316667 units, and position it at the center of the top surface of the rectangular block.
cylinder = cq.Workplane("XY").circle(0.158333).extrude(0.116667).translate((0, 0, 0.633333))

# Step 4: Cut out a rectangular cavity from the bottom of the block, centered and with specified dimensions, and recessed by 0.05 units from the bottom surface.
cavity = cq.Workplane("XY").rect(0.411666, 0.411666).extrude(0.533333).translate((0, 0, -0.05))

# Combine the steps into a single workflow
result = block.union(cylinder).cut(cavity)

# Translate the entire model so that the base of the rectangle aligns with the ground plane
result = result.translate((0, 0, 0.633333+ 0.05 + 0.533333))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")