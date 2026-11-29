import cadquery as cq

# Rectangle block parameters
length = 1.09115
width = 1.5
height = 0.361568

# Cylinder parameters
diameter = 0.427203
radius = diameter / 2
cyl_height = 0.271176

# Create rectangular block
block = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Center point on top face
center_x = 0
center_y = 0

# Add cylinder to the top face
result = (
    block.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .center(center_x, center_y)
    .circle(radius)
    .extrude(cyl_height)
)

# Export as STL
result.val().exportStl("ToT.stl")