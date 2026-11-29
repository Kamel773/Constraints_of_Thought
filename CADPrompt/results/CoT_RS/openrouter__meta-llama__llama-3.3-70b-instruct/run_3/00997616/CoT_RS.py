from cadquery import cq

# Draw a sketch of a rectangle
rect = cq.Workplane('XY').rect(1.30586, 0.616516)

# Attach an isosceles triangle on top
triangle = cq.Workplane('XY').moveTo(0, 0.616516).lineTo(1.30586/ 2, 1.25576 - 0.616516).lineTo(1.30586, 0.616516).close()

# Combine the rectangle and triangle
combined = rect.union(triangle)

# Cut out small triangles from the bottom-left and bottom-right corners
cutout1 = cq.Workplane('XY').moveTo(0, 0).lineTo(0.019678, 0).lineTo(0, 0.101205).close()
combined = combined.cut(cutout1)
cutout2 = cq.Workplane('XY').moveTo(1.30586, 0).lineTo(1.30586 -019678, 0).lineTo(1.30586, 0.101205).close()
combined = combined.cut(cutout2)

# Extrude the entire sketch upwards
extruded = combined.extrude(0.023051)

# Rotate the resulting 3D object by -90 degrees around the Z-axis
rotated = extruded.rotate((0, 0,0), (0,0, 1), -90)

# Translate the resulting 3D object to position the center at approximately (0.605354, -0.75, 0)
translated = rotated.translate((0.605354, -0.75, 0))

# Save the result
translated.val().exportStl('CoT_RS.stl')