from cadquery import cq

# Define the base length and height of the isosceles triangle.
base_length = 0.95149
height = 0.15482

# Create an isosceles triangle with the given base length and height.
t = cq.Workplane("XY")
triangle = (t.lineTo(base_length/2, 0)
                 .lineTo(base_length/2, height)
                 .lineTo(-base_length/2, height)
                 .lineTo(-base_length/2, 0)
                 .close()
                 .extrude(0.11183))

# Verify the dimensions of the extruded 3D object.
triangle.val().exportStl("Const.stl")