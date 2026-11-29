from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
base = cq.Workplane("XY").rect(0.337772, 0.75).extrude(0.021792)

# Step 2: Calculate the dimensions of the smaller rectangle to subtract from the base.
small_rect_length = 0.337772 - 2 * 0.01816
small_rect_width = 0.75 - 2 * 0.01816
small_rect_height = 0.021792

# Step 3: Position the smaller rectangle at the center of the base plate.
small_rect = cq.Workplane("XY").rect(small_rect_length, small_rect_width).extrude(small_rect_height).translate((0.01816, 0.01816, 0))

# Step 4: Subtract the smaller rectangle from the base plate to form the U-shape.
u_shape = base.cut(small_rect)

# Step 5: Extrude the U-shaped sketch by a small amount to create the 3D object.
u_shape_3d = u_shape.faces("<Z").workplane().rect(0.337772, 0.75).extrude(0.01)

# Save the output with .val().exportStl("Const.stl")
u_shape_3d.val().exportStl("Const.stl")