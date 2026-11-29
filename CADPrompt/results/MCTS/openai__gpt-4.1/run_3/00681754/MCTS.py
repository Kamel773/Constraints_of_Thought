import cadquery as cq

# Create the rectangular block
length = 1.09115
width = 1.5
height = 0.361568
block = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Cylinder parameters
cyl_dia = 0.427203
cyl_height = 0.271176

# Add cylinder on top face, centered
result = (
    block
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(cyl_dia / 2)
    .extrude(cyl_height)
)

# Export to STL
result.val().exportStl("MCTS.stl")