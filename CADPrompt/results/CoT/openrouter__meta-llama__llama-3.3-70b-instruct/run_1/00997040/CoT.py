from cadquery import cq

# Define the dimensions
length = 0.75
height = 0.0018
width = 0.042
square_side_length = 0.021
smaller_square_side_length = 0.0192
depth = 0.84

# Create a sketch for the side profile
profile = (cq.Sketch()
              .rect(length, height)
              .add(cq.Sketch().rect(square_side_length, square_side_length)
                   .translate((length/2 - square_side_length/2, -height/2)))
              .add(cq.Sketch().rect(smaller_square_side_length, smaller_square_side_length)
                   .translate((length/2 - smaller_square_side_length/2, -height/2 + square_side_length)))
              )

# Extrude the profile to create the 3D object
obj = profile.extrude(depth)

# Save the object as an STL file
obj.val().exportStl("CoT.stl")