from cadquery import cq

# Create a new CadQuery assembly
result = (cq.Workplane("XY")
           # Draw a right triangle with a base of0.20312 units and a height of0.20312 units
           .polygon(3, 0.20312)
           # Extrude the triangle to a height of 0.75 units
           .extrude(0.75)
           # Rotate the resulting 3D object by -90 degrees around the Y-axis
           .rotate((0, 1, 0), (0, 0, 0), -90)
           )

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")