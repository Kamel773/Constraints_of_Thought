# Import the necessary libraries
from cadquery import cq

# Create a new CADQuery assembly
result = cq.Workplane("XY").circle(0.75).extrude(0.20923)

# Export the result as an STL file
result.val().exportStl("ToT.stl")