from cadquery import Assembly, Sketch
# Create a new CadQuery assembly
assy = Assembly()
# Define the dimensions
horizontal_length = 0.024896
vertical_length = 0.752339
depth = 0.018672
# Create a sketch for the L-shaped object
L_shape = (Sketch()
            .segment((0, 0), (horizontal_length, 0))
            .spline([(horizontal_length, 0), (horizontal_length, vertical_length/3), (0, vertical_length)])
            .segment((0, vertical_length), (0, 0)))
# Extrude the sketch to create the 3D object
L_shape_3d = L_shape.extrude(depth)
# Add the 3D object to the assembly
assy.add(L_shape_3d)
# Save the assembly as an STL file
assy.val().exportStl("CoT_RS.stl")