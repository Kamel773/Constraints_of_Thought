# Import the necessary library
from cadquery import cq

# Create a new CAD query object
result = cq.Workplane("XY").circle(0.475).extrude(0.475)

# Draw a rectangle on the top surface of the cylinder
result = result.faces(">Z").workplane().rect(0.38, 0.7, centered=True).extrude(-0.2375)

# Export the CAD model as an STL file
result.val().exportStl("ToT.stl")