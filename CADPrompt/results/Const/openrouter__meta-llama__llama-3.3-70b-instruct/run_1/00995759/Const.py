from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
result = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.1)

# Step 2: Create a rectangular base plate with specified height and subtract it from the original one.
result = result.faces('>Z').extrude(0.375 - 0.1)

# Step 3: Sketch a semi-circle with a diameter of 0.5357 units on one of the longer sides of the rectangle.
semicircle = cq.Workplane("XY").circle(0.5357/2)

# Position the semi-circle on one of the longer sides of the rectangle
semicircle = semicircle.translate((0, -0.25, 0))

# Step 4: Negatively extrude the semi-circle to create a cutout in the original rectangular object.
result = result.cut(semicircle.extrude(0.375 - 0.1, combine=False))

# Save the result as an STL file
result.val().exportStl("Const.stl")