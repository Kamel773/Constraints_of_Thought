from cadquery import cq

# Draw a sketch of an L shape
L_shape = (cq.Workplane("XY")
              .moveTo(0, 0)
              .lineTo(0.75, 0)
              .lineTo(0.75, 0.015)
              .lineTo(0.9, 0.015)
              .lineTo(0.9, 0.165)
              .lineTo(0, 0.165)
              .lineTo(0, 0.015)
              .close())

# Extrude the sketch to form the 3D object
L_bracket = (cq.Workplane("XY")
              .add(L_shape)
              .extrude(0.3))

# Save the output as an STL file
result = L_bracket.val().exportStl("CoT.stl")