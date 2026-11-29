from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY")

# Draw the L-shaped sketch
L_shape = (cq.Workplane("XY")
             .moveTo(0, 0)
             .lineTo(0.75, 0)
             .lineTo(0.75, 0.015)
             .lineTo(0.9, 0.015)
             .lineTo(0.9, 0)
             .close()
             )

# Add the top extension to the L shape
L_shape = (L_shape
            .moveTo(0, 0.015)
            .lineTo(0, 0.165)
            .lineTo(0.75, 0.165)
            .lineTo(0.75, 0.015)
            .close()
            )

# Extrude the L-shaped sketch to form the 3D object
L_bracket = (L_shape
               .extrude(0.3)
               )

# Save the result as an STL file
result = L_bracket.val().exportStl("CoT.stl")