from cadquery import cq

cq.Workplane
# Create a new CadQuery assembly is not needed for this example

# Draw an isosceles triangle with a base length of 0.95149 units and a height of 0.15482 units
triangle = cq.Workplane('XY').moveTo(-0.475745, 0).lineTo(0.475745, 0).lineTo(0, 0.15482).close()

# Extrude the triangle by 0.11183 units to form a 3D object
extruded_triangle = triangle.extrude(0.11183)

# Save the result as an STL file
extruded_triangle.val().exportStl("CoT.stl")