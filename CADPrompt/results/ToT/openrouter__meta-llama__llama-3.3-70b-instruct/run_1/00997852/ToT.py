# Import the necessary libraries
from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(1.5, 0.153061).extrude(0.918367)

# Create a new workplane at the top of the previous result, centered at the same point
result = result.faces("<Z").workplane().rect(1.43878 / 2, 0.841837 / 2).extrude(0.229592)

# Save the output as an STL file
result.val().exportStl("ToT.stl")