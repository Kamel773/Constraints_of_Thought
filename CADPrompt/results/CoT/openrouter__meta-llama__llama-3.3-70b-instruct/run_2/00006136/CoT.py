from cadquery import cq

# Create a right triangle with a base length of 1.04094 units and a height of 0.465517 units
triangle = cq.Workplane("XY").moveTo(0, 0).lineTo(1.04094, 0).lineTo(0, 0.465517).close()

# Extrude this shape by 0.75 units to form a 3D object
extruded_triangle = triangle.extrude(0.75)

# Save the output with .val().exportStl("CoT.stl")
extruded_triangle.val().exportStl("CoT.stl")