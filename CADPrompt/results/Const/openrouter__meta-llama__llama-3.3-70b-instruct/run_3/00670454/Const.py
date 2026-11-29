from cadquery import cq

# Define the dimensions
length = 1.125
width = 1.5
height = 0.039474
hole_diameter = 0.059211
hole_length_offset = 0.108553
hole_width_offset = 0.098684

# Create a rectangular base plate
result = (cq.Workplane("XY")
           .rect(length, width)
           .extrude(height)
           )

# Position the first hole at the top left of the rectangle
hole1 = (cq.Workplane("XY")
          .circle(hole_diameter / 2)
          .extrude(height)
          .translate([(hole_length_offset), (width - hole_width_offset - hole_diameter / 2), 0])
          )

# Position the second hole at the bottom left of the rectangle
hole2 = (cq.Workplane("XY")
          .circle(hole_diameter / 2)
          .extrude(height)
          .translate([(hole_length_offset), (hole_width_offset + hole_diameter / 2), 0])
          )

# Subtract the holes from the rectangle
result = result - hole1 - hole2

# Export the result as an STL file
result.val().exportStl("Const.stl")