from cadquery import cq

# Step 1: Sketch a circle with a diameter of 1.5 units to create the base of the first cylinder.
result = cq.Workplane('XY').circle(0.75).extrude(0.06)

# Step 2 & 3: Create the second cylinder inside the first one
result = result.faces('<Z').workplane().circle(0.375).extrude(0.375)

# Step 4: Cut off a small rectangle from the first cylinder
result = result.faces('<Z').workplane().rect(0.21, 0.45).translate((0.75/2 + 0.12, 0)).cutThruAll()

# Save the result as an STL file
result.val().exportStl('MCTS.stl')