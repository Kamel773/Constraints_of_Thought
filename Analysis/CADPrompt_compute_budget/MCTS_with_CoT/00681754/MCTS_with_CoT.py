import cadquery as cq
# Step 1: Sketch the rectangle on the XY plane
length = 1.09115
width = 1.5
height = 0.361568
cyl_dia = 0.427203
cyl_height = 0.271176
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)
# Step 2: On the top face, sketch and extrude the cylinder
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .circle(cyl_dia / 2)
    .extrude(cyl_height)
)
result.val().exportStl("MCTS_with_CoT.stl")