from cadquery import cq

cq = cq
# Create a new CADQuery assembly
assy = cq.Assembly()

# Create a sketch of a rectangle
rect = cq.Sketch()
rect = rect.rect(1.30586, 0.616516)

# Create an isosceles triangle and attach it to the top of the rectangle
tri = cq.Sketch()
tri = tri.triangle(1.30586, 1.25576 - 0.616516)

# Combine the rectangle and triangle sketches
sketch = rect.union(tri)

# Cut out small triangles from the bottom-left and bottom-right corners
cutout1 = cq.Sketch()
-cutout1 = cutout1.triangle(0.019678, 0.101205)
-cutout1 = cutout1.translate((0, 0))

-cutout2 = cq.Sketch()
-cutout2 = cutout2.triangle(0.019678, 0.101205)
-cutout2 = cutout2.translate((1.30586 - 0.019678, 0))

-sketch = sketch.cut(cutout1)
-sketch = sketch.cut(cutout2)

# Extrude the sketch upwards by 0.023051 units
plate = sketch.extrude(0.023051)

# Rotate the resulting 3D object by -90 degrees around the Z-axis
plate = plate.rotate((0, 0, 0), (0, 0, 1), -90)

# Translate the 3D object to position the center at approximately (0.605354, -0.75, 0)
plate = plate.translate((0.605354, -0.75, 0))

# Save the output as an STL file
plate.val().exportStl("ToT.stl")