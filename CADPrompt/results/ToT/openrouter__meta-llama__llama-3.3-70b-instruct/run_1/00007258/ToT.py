# Import the necessary libraries
from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.19091, 0.01705).extrude(0.75)

# Position the prism at the origin
result = result.translate((0, 0, 0))

# Save the result to an STL file
result.val().exportStl("ToT.stl")