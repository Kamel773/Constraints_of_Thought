from cadquery import Assembly, cq

# Step 1: Create a rectangular base plate with specified dimensions.
rect_base = cq.Workplane("XY").rect(0.5, 0.5).extrude(0.633333)

# Step 2: Add a cylinder on top of the rectangular block with specified dimensions and centered alignment.
cylinder = cq.Workplane("XY").circle(0.316667 / 2).extrude(0.116667)
cylinder = cylinder.translate((0, 0, 0.633333))

# Step 3: Hollow out a portion from the bottom of the rectangle to create a cavity with specified dimensions and centered alignment.
cavity = cq.Workplane("XY").rect(0.411666, 0.411666).extrude(0.533333)
cavity = cavity.translate((0.044167, 0.044167, -0.05))

# Combine all parts
model = rect_base.union(cylinder).cut(cavity)

# Step 4: Translate the entire model so that the base of the rectangle aligns with the ground plane.
model = model.translate((0, 0, -0.633333 + 0.05 + 0.533333))

# Export the model as an STL file
model.val().exportStl("Const.stl")