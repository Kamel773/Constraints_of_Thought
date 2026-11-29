from cadquery import cq

# Create a new CadQuery assembly
result = (cq.Workplane("XY")
           # Draw a right triangle with a base of 0.20312 units and a height of 0.20312 units
           .polyline([(0, 0), (0.20312, 0), (0, 0.20312)])
           # Close the polygon to create a face that can be extruded
           .close()
           # Extrude the triangle to a height of 0.75 units
           .extrude(0.75)
           # Rotate the resulting 3D object by -90 degrees around the Y-axis
           .rotateAboutCenter(cq.Vector(0, 1, 0), -90)
           )

# Save the output as an STL file
result.val().exportStl("CoT.stl")