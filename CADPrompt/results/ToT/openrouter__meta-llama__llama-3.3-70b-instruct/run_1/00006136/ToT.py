# Import the necessary libraries
from cadquery import cq

# Create a new CadQuery object
result = cq.Workplane("XY").moveTo(0, 0).lineTo(1.04094, 0).lineTo(1.04094, 0.465517).close().extrude(0.75)

# Save the output as an STL file
result.val().exportStl("ToT.stl")