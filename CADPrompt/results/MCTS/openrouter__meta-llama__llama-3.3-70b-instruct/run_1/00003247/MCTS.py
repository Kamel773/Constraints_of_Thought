from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.7 units by 0.3 units as the base of the prism.
rect_prism = cq.Workplane("XY").rect(0.7, 0.3)

# Step 2: Extrude the sketched rectangle to a height of 0.3 units to create the rectangular prism.
rect_prism = rect_prism.extrude(0.3)

# Step 3: Position the rectangular prism to be centered at the origin to finalize its placement in the CAD model.
rect_prism = rect_prism.translate((0, 0, -0.15))

# Step 4: Confirm the dimensions and placement of the rectangular prism to ensure accuracy and completeness of the CAD model.
print(rect_prism.val().BoundingBox().xmin, rect_prism.val().BoundingBox().xmax, rect_prism.val().BoundingBox().ymin, rect_prism.val().BoundingBox().ymax, rect_prism.val().BoundingBox().zmin, rect_prism.val().BoundingBox().zmax)

# Save the output with .val().exportStl("MCTS.stl")
rect_prism.val().exportStl("MCTS.stl")