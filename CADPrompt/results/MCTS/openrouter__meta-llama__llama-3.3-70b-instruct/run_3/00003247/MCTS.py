from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.3 units and a width of 0.7 units as the base of the prism.
rect = cq.Workplane("XY").rect(0.3, 0.7)

# Step 2: Extrude the sketched rectangle to a height of 0.3 units to form the rectangular prism.
prism = rect.extrude(0.3)

# Step 3: Position the rectangular prism at the desired coordinates to finalize its placement in the CAD model.
# For simplicity, we'll place it at the origin (0, 0, 0)
final_prism = prism

# Save the output as an STL file
final_prism.val().exportStl("MCTS.stl")