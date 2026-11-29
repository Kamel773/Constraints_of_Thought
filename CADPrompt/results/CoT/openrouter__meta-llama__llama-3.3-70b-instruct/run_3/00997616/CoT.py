from cadquery import cq

# Draw a sketch of a rectangle
rect = cq.Workplane("XY").rect(1.30586, 0.616516)

# Attach an isosceles triangle on top of the rectangle
triangle = cq.Workplane("XY").moveTo(0, 0.616516).lineTo(1.30586/ 2,1.25576).lineTo(1.30586, 0.616516).close()

# Combine the rectangle and triangle sketches
sketch = rect.union(triangle.val())

# Cut out small triangles from the bottom-left and bottom-right corners of the rectangle
cutout1 = cq.Workplane("XY").moveTo(0, 0).lineTo(0.019678, 0).lineTo(0, 0.101205).close()
_cutout1= sketch.cut(cutout1.val())

# Cut out the second triangle
cutout2 = cq.Workplane("XY").moveTo(1.30586, 0).lineTo(1.285322, 0).lineTo(1.30586, 0.101205).close()
_sketch = _cutout1.cut(cutout2.val())

# Extrude the sketch upwards by 0.023051 units
plate = _sketch.extrude(0.023051)

# Rotate the resulting 3D object by -90 degrees around the Z-axis and translate it to position the center at approximately (0.605354, -0.75, 0)
result = plate.rotate((0, 0, 0), (0, 0, 1), -90).translate((0.605354, -0.75, 0))

# Save the output as an STL file
result.val().exportStl("CoT.stl")