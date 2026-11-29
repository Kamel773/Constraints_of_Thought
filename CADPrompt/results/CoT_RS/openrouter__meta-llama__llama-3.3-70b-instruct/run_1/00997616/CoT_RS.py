from cadquery import cq

# Create a new CadQuery workplane
workplane = cq.Workplane("XY")

# Draw a rectangle with dimensions approximately 1.30586 units in width and 0.616516 units in height
rectangle = workplane.rect(1.30586, 0.616516)

# Attach an isosceles triangle on top of the rectangle
triangle_height = 1.25576 - 0.616516
triangle = (workplane.move(cq.Vector(0, 0.616516))
               .line(cq.Vector(0, 0.616516 + triangle_height))
               .line(cq.Vector(1.30586 / 2, 0.616516))
               .line(cq.Vector(0, 0.616516))
               .close().consolidate())

# Combine the rectangle and triangle into a single sketch
sketch = rectangle.union(triangle)

# Cut out small triangles from the bottom-left and bottom-right corners of the rectangle
cutout1 = (workplane.move(cq.Vector(0, 0))
            .line(cq.Vector(0.019678, 0))
            .line(cq.Vector(0, 0.101205))
            .line(cq.Vector(0, 0))
            .close().consolidate())
cutout2 = (workplane.move(cq.Vector(1.30586, 0))
            .line(cq.Vector(1.30586 - 0.019678, 0))
            .line(cq.Vector(1.30586, 0.101205))
            .line(cq.Vector(1.30586, 0))
            .close().consolidate())

# Subtract the cutouts from the sketch
sketch = sketch.cut(cutout1).cut(cutout2)

# Extrude the sketch upwards by 0.023051 units
plate = sketch.extrude(0.023051)

# Rotate the resulting 3D object by -90 degrees around the Z-axis
plate = plate.rotate((0,0, 1), -90)

# Translate the resulting 3D object to position the center at approximately (0.605354, -0.75, 0)
plate = plate.translate((0.605354, -0.75, 0))

# Save the resulting 3D object as an STL file
plate.val().exportStl("CoT_RS.stl")