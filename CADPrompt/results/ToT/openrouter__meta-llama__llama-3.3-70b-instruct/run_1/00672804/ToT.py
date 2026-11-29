# Import the necessary libraries
from cadquery import cq

# Create a new CADQuery assembly
result = cq.Workplane("XY").rect(1.5, 1.5).extrude(0.1125)

# Create a small hole in the center of the square
result = result.faces("<Z").workplane().hole(0.075)

# Save the output as an STL file
result.val().exportStl("ToT.stl")