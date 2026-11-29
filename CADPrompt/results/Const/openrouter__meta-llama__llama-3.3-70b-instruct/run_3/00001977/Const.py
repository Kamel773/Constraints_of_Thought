from cadquery import cq

# Create a right triangle with a base and height of 0.20312 units.
triangle = (cq.Workplane("XY")
              .polygon(3, 0.20312))

# Extrude the triangle to a height of 1 units.
extrusion = triangle.extrude(1)

# Extrude the resulting object to a height of 0.75 units.
result = extrusion.faces("<Z").workplane().rect(0.20312, 0.20312).extrude(0.75)

# Rotate the resulting 3D object by -90 degrees around the Y-axis.
result = result.rotate((0, 0, 0), (0, 1, 0), -90)

# Export the result as an STL file
result.val().exportStl("Const.stl")