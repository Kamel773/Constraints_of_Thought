from cadquery import cq

# Create a new CadQuery assembly
L_shape = cq.Workplane('XY').moveTo(0, 0).line(0.024896, 0).threePointArc((0.024896, 0.752339), (0, 0.752339)).close()

# Extrude the L shape to create the 3D object
L_shape = L_shape.extrude(0.018672)

# Save the 3D object as an STL file
L_shape.val().exportStl("CoT.stl")