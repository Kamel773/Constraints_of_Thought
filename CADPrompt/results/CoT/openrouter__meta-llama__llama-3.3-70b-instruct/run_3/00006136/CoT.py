from cadquery import cq

# Create a new CadQuery object
triangle = (cq.Workplane("XY")
              .moveTo(0, 0)
              .lineTo(1.04094, 0)
              .lineTo(0, 0.465517)
              .close())

# Extrude the triangle by 0.75 units to form a 3D object
extruded_triangle = triangle.extrude(0.75)

# Save the result as an STL file
extruded_triangle.val().exportStl("CoT.stl")