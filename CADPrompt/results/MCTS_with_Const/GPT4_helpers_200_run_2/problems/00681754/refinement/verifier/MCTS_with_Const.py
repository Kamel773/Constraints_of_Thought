import cadquery as cq

# Dimensions
length = 1.09115
width = 1.5
height = 0.361568
cyl_dia = 0.427203
cyl_height = 0.271176

# Create the rectangular block (centered at origin)
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Add cylinder on top, centered
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(cyl_dia / 2)
    .extrude(cyl_height)
)

result.val().exportStl("MCTS_with_Const.stl")
