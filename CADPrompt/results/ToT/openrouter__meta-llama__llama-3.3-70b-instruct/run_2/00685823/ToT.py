# Import the necessary library
from cadquery import cq

# Define the square dimensions
length = 0.668421
width = 0.334211

# Define the circle diameter
circle_diameter = 0.2625

# Create a new CADQuery assembly
result = cq.Workplane("XY").rect(length, width).extrude(-0.668421)

# Create the circular cutout
result = result.faces("<Z").workplane().moveTo(length - circle_diameter, width - circle_diameter).circle(circle_diameter / 2).cutThruAll()

# Save the output as an STL file
result.val().exportStl("ToT.stl")