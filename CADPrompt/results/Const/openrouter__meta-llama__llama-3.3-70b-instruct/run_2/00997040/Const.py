# Import the necessary library
from cadquery import cq

# Define the dimensions
length = 0.75
height = 0.0018
width = 0.042
square_side_length = 0.021
smaller_square_side_length = 0.0192
extrusion_depth = 0.84

# Create a thin rectangular base
rect = cq.Workplane("XY").rect(length, width).extrude(height)

# Sketch a square on top of the rectangle
square = cq.Workplane("XY").moveTo(length / 2 - square_side_length / 2, width - square_side_length / 2).rect(square_side_length, square_side_length).extrude(height)

# Add another square above the first square
smaller_square = cq.Workplane("XY").moveTo(length / 2 - smaller_square_side_length / 2, width - square_side_length / 2 + square_side_length).rect(smaller_square_side_length, smaller_square_side_length).extrude(height)

# Combine the shapes to form a closed shape
combined_shape = rect.union(square).union(smaller_square)

# To fix the error, we need to create a single Workplane and perform all operations on it.
# We will create the squares as holes in the rectangle instead of separate extrusions.
result = (cq.Workplane("XY")
          .rect(length, width)
          .extrude(height)
          .faces("+Z")  # Select the top face
          .rect(length / 2 - square_side_length / 2, width - square_side_length / 2, forConstruction=True)
          .rect(length / 2 - smaller_square_side_length / 2, width - square_side_length / 2 + square_side_length, forConstruction=True)
          .extrude(extrusion_depth))

# Export the result as an STL file
result.val().exportStl("Const.stl")