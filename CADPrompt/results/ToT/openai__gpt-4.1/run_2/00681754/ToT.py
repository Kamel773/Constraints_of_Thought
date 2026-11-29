import cadquery as cq

# Dimensions
total_length = 1.09115
width = 1.5
block_height = 0.361568
cyl_diameter = 0.427203
cyl_height = 0.271176
cyl_radius = cyl_diameter / 2

# Create the rectangular block
block = (
    cq.Workplane("XY")
    .rect(total_length, width)
    .extrude(block_height)
)

# Create the cylinder on top, centered
result = (
    block
    .faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Export as STL
result.val().exportStl("ToT.stl")