# Import the necessary modules
from cadquery import cq

# Define the parameters of the trapezoid
base_width = 0.767871  # meters
_top_width = 1.04978  # meters
height = 0.576632  # meters
length = 0.012814  # meters

top_width = base_width + (1.04978 - 0.767871)
# Create the trapezoid
trapezoid = (cq.Workplane("XY")
              .rect(base_width, length)
              .extrude(height)
               )

# Create the top face of the trapezoid with the specified width
_top_face = (cq.Workplane("XY")
              .rect(top_width, length)
              .extrude(-height)
               )

# Combine the two faces to create the trapezoid shape
trapezoid = trapezoid.union(_top_face)

# Create the final trapezoid shape with the correct orientation and position
result = (cq.Workplane("XY")
          .add(trapezoid)
          .translate((0, 0, height/2))
          .rotate((0, 0, 0), (0, 1, 0), 90)
           )

# Save the result to an STL file
result.val().exportStl("CoT.stl")