from cadquery import cq

# Create a new CadQuery workplane
workplane = cq.Workplane('XY')

# Define the parameters
horizontal_length = 0.024896
vertical_length = 0.752339
extrude_depth = 0.018672

# Create a sketch for the L-shape
L_shape = (cq.Sketch()
             .segment((0, 0), (horizontal_length, 0))  # horizontal section
             .spline([(horizontal_length, 0), (horizontal_length + 0.1, 0.1), (horizontal_length + 0.2, 0.2)])  # curved section
             .segment((horizontal_length + 0.2, 0.2), (horizontal_length, vertical_length))  # vertical section
              )

# Extrude the sketch to create the 3D object
result = (workplane.placeSketch(L_shape)
                   .extrude(extrude_depth)
                    )

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")