from cadquery import cq

# Create a new CadQuery assembly
result = (cq.Workplane("XY")
       .rect(0.20312, 0.20312)
       .extrude(0.75)
       .rotateAboutCenter((0, 0, 1), 90))
       # Rotate around z axis by 90 degrees
# Save the resulting 3D object as an STL file
result.val().exportStl("CoT.stl")