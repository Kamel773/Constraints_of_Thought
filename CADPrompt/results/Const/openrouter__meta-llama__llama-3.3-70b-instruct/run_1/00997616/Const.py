from cadquery import cq

# Step 1: Create a rectangular base with specified dimensions.
rect = cq.Workplane("XY").rect(1.30586, 0.616516).extrude(0.616516)

# Step 2: Attach an isosceles triangle to the top of the rectangle to achieve the desired total height.
triangle_height = 1.25576 - 0.616516
triangle = cq.Workplane("XY").moveTo(0, 0.616516).lineTo(1.30586 / 2, 1.25576).lineTo(1.30586, 0.616516).close().extrude(0.001)
combined = rect.union(triangle)

# Step 3: Cut out small triangles from the bottom-left and bottom-right corners of the rectangle.
small_triangle_base = 0.019678
small_triangle_height = 0.101205
cutout1 = cq.Workplane("XY").moveTo(0, 0).lineTo(small_triangle_base, 0).lineTo(0, small_triangle_height).close().extrude(0.616516 + triangle_height + 0.001)
cutout2 = cq.Workplane("XY").moveTo(1.30586, 0).lineTo(1.30586 - small_triangle_base, 0).lineTo(1.30586, small_triangle_height).close().extrude(0.616516 + triangle_height + 0.001)
combined = combined.cut(cutout1).cut(cutout2)

# Step 4: Extrude is not needed here because we have already extruded while creating rect and triangle and cutouts
result = combined

# Step 5: Rotate the resulting 3D object by -90 degrees around the Z-axis.
rotated = result.rotate((0, 0, 0), (0, 0, 1), -90)

# Step 6: Translate the 3D object to position its center at the specified coordinates.
center_x = 0.605354
center_y = -0.75
center_z = 0
translated = rotated.translate((center_x, center_y, center_z))

# Save the result as an STL file
translated.val().exportStl("Const.stl")