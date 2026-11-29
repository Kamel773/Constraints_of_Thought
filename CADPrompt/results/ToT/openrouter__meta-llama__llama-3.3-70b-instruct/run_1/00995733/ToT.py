from cadquery import cq

# Create a new CADQuery assembly
assembly = cq.Assembly()

# Draw the L-shaped sketch
L_shape = (cq.Sketch()
              .segment((0, 0), (0.024896, 0))  # horizontal section
              .spline([(0.024896, 0), (0.024896, 0.1), (0, 0.752339)])  # curved section
              .segment((0, 0.752339), (0, 0.752339))  # vertical section
              )

# Extrude the sketch to create the 3D object
result = (cq.Workplane("XY")
           .placeSketch(L_shape)
           .extrude(0.018672)
           )

# Save the result to an STL file
result.val().exportStl("ToT.stl")