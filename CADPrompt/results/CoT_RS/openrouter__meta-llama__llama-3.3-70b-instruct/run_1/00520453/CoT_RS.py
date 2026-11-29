from cadquery import cq

# Define the base length and height of the triangle
base_length = 0.95149
height = 0.15482
extrude_length = 0.11183

# Create an isosceles triangle with the specified base length and height
triangle = cq.Workplane("XY").moveTo(0, -base_length/2).lineTo(base_length/2, -base_length/2).lineTo(0, height).close().extrude(extrude_length)

triangle.val().exportStl("CoT_RS.stl")