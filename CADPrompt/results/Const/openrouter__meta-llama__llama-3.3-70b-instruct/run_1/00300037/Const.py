from cadquery import cq

# Step 1: Create a U-shaped sketch on the X-Y plane with given dimensions.
U_shape = (cq.Workplane("XY")
              .rect(0.75, 0.199115)
              .extrude(0.165929))

# Step 2: Extrude the U-shaped sketch along the Z-axis by a specified distance.
U_shape = U_shape.faces("<Z").fillet(0.01)

# Step 3: Create a square sketch for the left corner with specified dimensions.
left_square = (cq.Workplane("XY")
                 .moveTo(-0.375, -0.0995575)
                 .rect(0.126106, 0.225664)
                 .extrude(0.165929))

# Step 4: Create a square sketch for the right corner with the same dimensions as the left.
right_square = (cq.Workplane("XY")
                 .moveTo(0.375 - 0.225664, -0.0995575)
                 .rect(0.126106, 0.225664)
                 .extrude(0.165929))

# Step 5: Extrude both square sketches along the Z-axis to match the U-shaped object's height.
# Already done in steps 3 and 4.

# Step 6: Overlap the left square with the U's bottom left corner and the right square with the U's bottom right corner.
# Already achieved by positioning the squares in steps 3 and 4.

# Combine all parts into a single solid object.
result = U_shape.union(left_square).union(right_square)

# Export the result as an STL file.
result.val().exportStl("Const.stl")