import cadquery as cq

# Dimensions
base_length = 0.307377
base_width = 0.307377
base_height = 0.012295
pillar_length = 0.307377
pillar_width = 0.184426
pillar_height = 0.737705

# 1. Sketch base square and extrude
pillar = (
    cq.Workplane("XZ")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# 2. Sketch pillar rectangle on top face and extrude
pillar = (
    pillar
    .faces("+Y")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(pillar_length, pillar_width)
    .extrude(pillar_height)
)

# Export as STL
pillar.val().exportStl("MCTS.stl")