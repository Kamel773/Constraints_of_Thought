from cadquery import Assembly, cq

# Create a new CadQuery assembly
assy = Assembly()

# Draw a sketch of an L shape
L_shape = (cq.Sketch()
              .segment((0, 0), (0.75, 0))  # base of the L
              .segment((0.75, 0), (0.75, 0.3))  # vertical part of the L
              )

# Extrude the sketch to form the main body of the bracket
main_body = L_shape.extrude(0.015)

# Create a top extension on the bracket
extension = (cq.Sketch()
             .segment((0.75, 0.3), (0.75 + 0.15, 0.3))  # top extension
             .segment((0.75 + 0.15, 0.3), (0.75+ 0.15, 0))  # vertical part of the extension
             ).extrude(0.015)

# Add the main body and the extension to the assembly
assy.add(main_body)
assy.add(extension)

# Save the assembly as an STL file
assy.val().exportStl("CoT_RS.stl")