# Import the necessary library
from cadquery import cq

# Define the dimensions of the original rectangle
length = 0.03547
width = 1.27689
height = 0.14188

# Define the dimensions of the holes
hole_length = 0.03547
hole_width = 0.5677508
hole_height = 0.094585

# Define the padding between the holes
padding = 0.047292

# Calculate the position of the holes
hole_position = (width - hole_width * 2 - padding) / 2

# Create the original rectangle
result = (cq.Workplane("XY")
           .rect(length, width)
           .extrude(height)
           )

# Sketch the holes
result = (result.faces("+Z")
           .workplane()
           .rect(hole_length, hole_width)
           .extrude(-hole_height)
           .translate((hole_position, 0, 0))
           .union(
               result.faces("+Z")
               .workplane()
               .rect(hole_length, hole_width)
               .extrude(-hole_height)
               .translate((width - hole_position - hole_width, 0, 0))
               )
           )

# Translate the final part
result = result.translate((0, 0.111555, -height/2))

# Save the output as an STL file
result.val().exportStl("ToT.stl")