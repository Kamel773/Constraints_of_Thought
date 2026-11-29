from cadquery import cq

# Create a new CadQuery assembly
L_shaped_object = (cq.Workplane("XY")
                     .moveTo(0, 0)
                     .line(0.024896, 0)
                     .spline([(0.024896, 0), (0, 0.752339)])
                     .line(0, -0.752339)
                     .close())  # Close the sketch before extruding

# Extrude the sketch to create the 3D object
L_shaped_object = L_shaped_object.extrude(0.018672)

# Save the output as an STL file
L_shaped_object.val().exportStl("CoT.stl")