from cadquery import Assembly, Workplane, Sketch

# Create a new CadQuery assembly
assy = Assembly()

# Draw a sketch of an L shape
L_shape = (Sketch()
              .segment((0, 0), (0.75, 0))  # bottom of L
              .segment((0.75, 0), (0.75, 0.3))  # right side of L
              .segment((0.75, 0.3), (0.6, 0.3))  # top of L
              .segment((0.6, 0.3), (0.6, 0.015))  # left side of top extension
              .segment((0.6, 0.015), (0, 0.015))  # bottom of top extension
              .close())

# Extrude the sketch to form the 3D object
L_bracket = (Workplane('XY').add(L_shape).extrude(0.015))

# Add the top extension to the bracket
L_bracket = (L_bracket.faces('>Z').workplane().rect(0.15, 0.015).extrude(0.015))

# Save the output as an STL file
L_bracket.val().exportStl('CoT_RS.stl')