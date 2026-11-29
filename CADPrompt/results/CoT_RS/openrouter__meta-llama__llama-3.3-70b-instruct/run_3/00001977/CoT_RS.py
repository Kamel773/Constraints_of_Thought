from cadquery import cq

# Create a new CadQuery object
result = (cq.Workplane("XY")
           # Draw a right triangle with a base of 0.20312 units and a height of 0.20312 units
           .moveTo(0, 0)
           .lineTo(0.20312, 0)
           .lineTo(0, 0.20312)
           .close()
           # Extrude the triangle to a height of 0.75 units
           .extrude(0.75)
           # Rotate the resulting 3D object by -90 degrees around the Y-axis
           .rotate(cq.Vector(0, 1, 0), -90)
           )

# Save the output with .val().exportStl("CoT_RS.stl")
result.val().exportStl("CoT_RS.stl")