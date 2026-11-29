from cadquery import cq

# Create a new CadQuery assembly
assembly = cq

# Define the dimensions
horizontal_length = 0.024896
vertical_length = 0.752339
extrude_depth = 0.018672

# Create a sketch for the L shape
L_shape = (cq.Sketch()
              .segment((0, 0), (horizontal_length, 0))  # horizontal section
              .segment((horizontal_length, 0), (horizontal_length, vertical_length))  # vertical section
              .segment((horizontal_length, vertical_length), (0, vertical_length))  # top section
              .segment((0, vertical_length), (0, 0))  # close the sketch
              )

# Extrude the sketch to create the 3D object
L_shape_3d = L_shape.extrude(extrude_depth)

# Save the 3D object as an STL file
L_shape_3d.val().exportStl("CoT_RS.stl")