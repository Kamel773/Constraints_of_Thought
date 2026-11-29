import cadquery as cq
# Step 1: Create the outer rectangle profile
outer_length = 0.1875
outer_width = 0.1875
extrude_height = 0.75
padding = 0.014063
inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding
result = (
    cq.Workplane('XY')
    .rect(outer_length, outer_width)
    .extrude(extrude_height)
)
# Step 3: Hollow out the pipe by cutting the inner rectangle
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .rect(inner_length, inner_width)
    .cutBlind(-extrude_height)
)
# Rotate 90 degrees around the x-axis
result = result.rotate((0, 0, 0), (1, 0, 0), 90)
result.val().exportStl("MCTS_with_CoT.stl")