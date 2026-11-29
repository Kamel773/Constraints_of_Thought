from cadquery import cq

# Draw a sketch of an L shape
L_shape = (
    cq.Sketch()
   .segment((0, 0), (0.75, 0))  # base of the L
   .segment((0.75, 0), (0.75, 0.015))  # vertical part of the L
   .segment((0.75, 0.015), (0, 0.015))  # top of the L
   .segment((0,0.015), (0, 0))  # close the L shape
   .close()
)

# Extrude the sketch to form the 3D object
main_body = (
    L_shape
   .extrude(0.3)  # extrude the L shape by 0.3 units
)

# Create the top extension
extension = (
    cq.Sketch()
   .segment((0.75 -0.15, 0.015), (0.75, 0.015))  # base of the extension
   .segment((0.75, 0.015), (0.75,0.015 + 0.015))  # vertical part of the extension
   .segment((0.75,0.015 +0.015), (0.75 - 0.15,0.015 + 0.015))  # top of the extension
   .segment((0.75 - 0.15,0.015 +0.015), (0.75 - 0.15, 0.015))  # close the extension
   .close()
   .extrude(0.3)  # extrude the extension by 0.3 units
)

# Combine the main body and extension into a compound
compound = main_body.union(extension)

# Save the compound as an STL file
compound.val().exportStl("ToT.stl")