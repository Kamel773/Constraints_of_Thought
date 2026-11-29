from cadquery import cq

# Create a new CADQuery object
plate = cq.Workplane("XY").rect(1.30586, 0.616516).extrude(0.023051)

# Attach an isosceles triangle on top of the rectangle
triangle = cq.Workplane("XY").moveTo(0, 0.616516).lineTo(1.30586 / 2, 1.25576).lineTo(1.30586, 0.616516).close().extrude(0.023051)

# Combine the rectangle and triangle
sketch = plate.union(triangle)

# Cut out small triangles from the bottom-left and bottom-right corners
cutout1 = cq.Workplane("XY").moveTo(0, 0).lineTo(0.019678, 0).lineTo(0, 0.101205).close().extrude(0.023051)
ct1 = sketch.cut(cutout1)

cutout2 = cq.Workplane("XY").moveTo(1.30586 - 0.019678, 0).lineTo(1.30586, 0).lineTo(1.30586, 0.101205).close().extrude(0.023051)
ct2 = ct1.cut(cutout2)

# Rotate the resulting 3D object by -90 degrees around the Z-axis
rotated_plate = ct2.rotate((0, 0, 1), -90)

# Translate the resulting 3D object to position the center at approximately (0.605354, -0.75, 0)
translated_plate = rotated_plate.translate((0.605354, -0.75, 0))

# Save the output as an STL file
translated_plate.val().exportStl("ToT.stl")