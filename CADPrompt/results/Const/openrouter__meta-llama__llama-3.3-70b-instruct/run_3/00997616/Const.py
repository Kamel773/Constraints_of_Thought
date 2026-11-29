from cadquery import cq

# Create a rectangular base plate
plate = cq.Workplane("XY").rect(1.30586, 0.616516)

# Extrude the rectangle to create a 3D solid
extrusion_height = 0.023051
plate = plate.extrude(extrusion_height)

# Attach an isosceles triangle to the top of the rectangle
triangle_height = 1.25576 - 0.616516
plate = plate.faces("<Z").fillet(0.01).wires().vertices("<Y").lineTo(1.30586/2, triangle_height).lineTo(0, 0).close()

# Cut out small triangles from the bottom-left and bottom-right corners
plate = plate.faces("<Z").wires().offset(-19678/100000, "X").offset(-0.101205, "Y")
plate = plate.faces("<Z").wires().offset(19678/100000, "X").offset(-0.101205, "Y")

# Rotate the resulting 3D object by -90 degrees around the Z-axis
plate = plate.rotate((0,0,1), (0,0,0), -90)

# Translate the 3D object to position the center at the specified coordinates
translation_x = 0.605354
translation_y = -0.75
translation_z = 0
plate = plate.translate((translation_x, translation_y, translation_z))

# Save the output as an STL file
plate.val().exportStl("Const.stl")