from cadquery import cq

# Create a new CadQuery assembly
plate = cq.Workplane("XY").rect(1.30586, 0.616516)

# Draw an isosceles triangle on top of the rectangle
triangle = (cq.Workplane("XY").moveTo(0, 0.616516).lineTo(1.30586/2, 1.25576 - 0.616516).lineTo(0, 0.616516).close().extrude(0.023051))
plate = plate.union(triangle)

# Cut small triangles from the bottom-left and bottom-right corners
cut1 = cq.Workplane("XY").moveTo(0, 0).lineTo(0.019678, 0).lineTo(0, 0.101205).close().extrude(0.023051)
plate = plate.cut(cut1)
cut2 = cq.Workplane("XY").moveTo(1.30586, 0).lineTo(1.30586 - 0.019678, 0).lineTo(1.30586, 0.101205).close().extrude(0.023051)
plate = plate.cut(cut2)

# Extrude the sketch upwards - already extruded­n# Rotate and translate the 3D object
plate = plate.rotate((0, 0, 1), (0, 0, 0), -90).translate((0.605354, -0.75, 0))

# Save the output as STL
plate.val().exportStl("CoT.stl")