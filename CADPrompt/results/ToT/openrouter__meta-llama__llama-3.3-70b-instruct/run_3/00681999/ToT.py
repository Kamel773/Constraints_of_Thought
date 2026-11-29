# Import the necessary library
from cadquery import cq

# Create a new CAD query object
result = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.25)

# Create a square cutout
square_cutout = cq.Workplane("XY").rect(0.25, 0.25).translate((0.75/2 - 0.25/2, 0.5/2 - 0.25/2, 0))

# Subtract the cutout from the main shape
result = result.cut(square_cutout.extrude(0.25))

# Save the output as an STL file
result.val().exportStl("ToT.stl")