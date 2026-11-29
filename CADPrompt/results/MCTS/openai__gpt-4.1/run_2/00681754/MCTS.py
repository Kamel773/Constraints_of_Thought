import cadquery as cq

# Dimensions
block_length = 1.09115
block_width = 1.5
block_height = 0.361568
cyl_diameter = 0.427203
cyl_height = 0.271176

# Create the rectangular block
result = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

# Add the centered cylinder on the top face
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")