# Import the necessary libraries
from cadquery import cq

# Create a new CADQuery object
result = cq.Workplane("XY").rect(0.475652, 0.049547).extrude(0.317101)

# Create a new workplane at the top of the previous object
result = result.faces(">Z").workplane().rect(0.475652, 0.198188).extrude(0.317101)

# Export the result to an STL file
result.val().exportStl("ToT.stl")