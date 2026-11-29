from cadquery import cq

# Step 1: Sketch a rectangle with length 0.59437 units and width 0.44577 units as the base of the prism.
rect_prism = cq.Workplane("XY").rect(0.59437, 0.44577)

# Step 2: Extrude the sketched rectangle to a height of 0.37148 units to form the rectangular prism.
rect_prism = rect_prism.extrude(0.37148)

# Step 3: Position the rectangular prism at the desired coordinates in the 3D space to finalize its location.
# For this example, we will position it at the origin (0, 0, 0)
rect_prism = rect_prism.translate((0, 0, 0))

# Save the output with.val().exportStl("MCTS.stl")
rect_prism.val().exportStl("MCTS.stl")