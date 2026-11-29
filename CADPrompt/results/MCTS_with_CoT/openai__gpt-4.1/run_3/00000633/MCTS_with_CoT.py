import cadquery as cq
block_length = 0.75
block_width = 0.1875
block_height = 0.00391
hole_diameter = 0.12512
result = (
    cq.Workplane('XY')
    .rect(block_length, block_width)
    .extrude(block_height)
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .hole(hole_diameter)
)
result.val().exportStl("MCTS_with_CoT.stl")