# Import the necessary libraries
from cadquery import cq

# Create a new CAD query workspace
work = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.25)

# Create a square cutout
cutout = cq.Workplane("XY").rect(0.25, 0.25).translate((0.75/2 - 0.25/2, 0.5/2 - 0.25/2))

# Subtract the cutout from the main shape
result = work.cut(cutout.extrude(0.25))

# Export the final shape as an STL file
result.val().exportStl("ToT.stl")