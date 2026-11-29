from cadquery import cq

# Define the main body dimensions of the L-shaped bracket
length = 0.75
width = 0.015
height = 0.3

# Define the dimensions of the top extension
extension_width = 0.15
extension_height = 0.015

# Create a sketch of the L shape for the main body
main_body = (cq.Workplane("XY")
               .rect(length, width)
               .extrude(height)
               )

# Create a sketch of the top extension
extension = (cq.Workplane("XY")
               .rect(extension_width, extension_height)
               .extrude(height)
               .translate((0, width / 2 + extension_height / 2, height))
               )

# Combine the main body and the top extension
result = main_body.union(extension)

# Save the result as an STL file
result.val().exportStl("Const.stl")