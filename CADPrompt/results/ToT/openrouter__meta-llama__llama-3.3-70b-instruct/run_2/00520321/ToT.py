# Import the necessary library
from cadquery import cq

# Define the dimensions of the rectangular prism
length = 1.23418
width = 0.617188
height = 0.75

cylinder_diameter = 0.380469
cylinder_height = 0.140625
padding = 0.118359

cq = cq

# Create the rectangular prism
result = cq.Workplane("XY").rect(length, width).extrude(height)

# Calculate the position of the cylinders
cylinder_spacing = (length - 2 * cylinder_diameter) / 2 - padding

# Create the cylinders
cylinder1 = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)
result = result.faces("<Z").workplane().center(cylinder_spacing, 0).union(cylinder1)

cylinder2 = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)
result = result.faces("<Z").workplane().center(-cylinder_spacing, 0).union(cylinder2)

# Save the result to an STL file
result.val().exportStl("ToT.stl")