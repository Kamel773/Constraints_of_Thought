from cadquery import cq

# Create a new CADQuery assembly
assy = cq

# Draw a sketch of an L shape
L_shape = (cq.Sketch()
           .segment((0, 0), (0.75, 0))  # base of L
           .segment((0.75, 0), (0.75, 0.015))  # vertical part of L
           .segment((0.75, 0.015), (0, 0.015))  # top of L
              )

# Extrude the L shape to form the main body of the bracket
main_body = L_shape.extrude(0.3)

# Draw a sketch of the top extension
extension_shape = (cq.Sketch()
                .segment((0.75, 0), (0.75 + 0.15, 0))  # base of extension
                .segment((0.75 + 0.15, 0), (0.75 + 0.15, 0.015))  # vertical part of extension
                .segment((0.75 + 0.15, 0.015), (0.75, 0.015))  # top of extension
                   )

# Extrude the extension shape to form the top extension of the bracket
extension = extension_shape.extrude(0.015)

# Combine the main body and the top extension to form the final bracket
bracket = main_body.union(extension)

# Save the bracket as an STL file
bracket.val().exportStl("ToT.stl")