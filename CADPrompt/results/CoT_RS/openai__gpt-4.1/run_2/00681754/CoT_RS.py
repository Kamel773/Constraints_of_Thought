import cadquery as cq

# Dimensions
block_length = 1.09115
block_width = 1.5
block_height = 0.361568

cyl_diameter = 0.427203
cyl_radius = cyl_diameter / 2
cyl_height = 0.271176

# Create the rectangular block
block = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

# Create the cylinder on top, centered
result = (
    block
    .faces("+Z").workplane()
    .center(0, 0)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")
