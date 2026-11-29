from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
rect = cq.Workplane('XY').rect(1.30586, 0.616516)

# Step 2: Attach an isosceles triangle on top of the rectangle to achieve the desired total height.
triangle_height = 1.25576 - 0.616516
triangle = cq.Workplane('XY').moveTo(0, 0.616516).lineTo(1.30586 / 2, 0.616516 + triangle_height).lineTo(1.30586, 0.616516).close()

# Step 3: Cut out small triangles from the bottom-left and bottom-right corners of the rectangle.
cutout_base = 0.019678
cutout_height = 0.101205
cutout1 = cq.Workplane('XY').moveTo(0, 0).lineTo(cutout_base, 0).lineTo(0, cutout_height).close()
cutout2 = cq.Workplane('XY').moveTo(1.30586 - cutout_base, 0).lineTo(1.30586, 0).lineTo(1.30586, cutout_height).close()

# Step 4: Extrude the modified sketch upwards to create the 3D plate with specified thickness.
extrusion_height = 0.023051
plate = rect.extrude(extrusion_height).faces('>Z').union(triangle.extrude(extrusion_height)).cut(cutout1.extrude(extrusion_height)).cut(cutout2.extrude(extrusion_height))

# Step 5: Rotate the resulting 3D object by -90 degrees around the Z-axis.
rotated_plate = plate.rotate((0, 0, 0), (0, 0, 1), -90)

# Step 6: Translate the 3D object to position its center at the specified coordinates.
translation_x = 0.605354
translation_y = -0.75
translation_z = 0
translated_plate = rotated_plate.translate((translation_x, translation_y, translation_z))

# Save the resulting 3D object to an STL file
translated_plate.val().exportStl("Const.stl")