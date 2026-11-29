from cadquery import cq

# Draw a sketch of a rectangle with dimensions approximately 1.30586 units in width and 0.616516 units in height
rect = cq.Workplane("XY").rect(1.30586, 0.616516)

# Augment this rectangle by attaching an isosceles triangle on top
tri = cq.Workplane("XY").moveTo(0, 0.616516).lineTo(1.30586/2,1.25576).lineTo(1.30586, 0.616516).close()

# Combine the rectangle and triangle into a single sketch
sketch = rect.union(tri)

# Modify the sketch by cutting out small triangles from the bottom-left and bottom-right corners of the rectangle
cutout1 = cq.Workplane("XY").moveTo(0, 0).lineTo(0.019678, 0).lineTo(0, 0.101205).close()
cutout2 = cq.Workplane("XY").moveTo(1.30586, 0).lineTo(1.30586 - 0.019678, 0).lineTo(1.30586, 0.101205).close()
sketch = sketch.cut(cutout1).cut(cutout2)

# Extrude the entire sketch upwards by 0.023051 units to create the 3D plate
plate = sketch.extrude(0.023051)

# Rotate the resulting 3D object by -90 degrees around the Z-axis
plate = plate.rotate((0,0,1), -90)

# Translate the resulting 3D object to position the center at approximately (0.605354, -0.75, 0)
plate = plate.translate((0.605354, -0.75, 0))

# Save the output with .val().exportStl("CoT.stl")
plate.val().exportStl("CoT.stl")