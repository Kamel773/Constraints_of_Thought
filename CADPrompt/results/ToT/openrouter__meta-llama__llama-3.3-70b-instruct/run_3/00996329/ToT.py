# Import the CADQuery library
from cadquery import cq

# Create a new CADQuery object
result = cq.Workplane("XY").moveTo(0, 0).lineTo(0.333333, 0).lineTo(0.333333, 0.083333).lineTo(0.666667, 0.083333).close()

# Extrude the object to form the 3D bracket
result = result.extrude(0.083333)

# Save the output as an STL file
result.val().exportStl("ToT.stl")