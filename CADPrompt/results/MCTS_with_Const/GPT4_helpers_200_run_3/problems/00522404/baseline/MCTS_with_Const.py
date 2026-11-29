import cadquery as cq
# Base dimensions
base_length = 0.307377
base_width = 0.307377
base_height = 0.012295
# Main pillar body dimensions
pillar_length = 0.307377
pillar_width = 0.184426
pillar_height = 0.737705
# Create the base on the XZ plane (CadQuery 'XY' workplane, Y is up)
result = (
    cq.Workplane('XY')
    .center(0, 0)
    .rect(base_length, base_width)
    .extrude(base_height)
)
# Add the pillar body, centered, on top of the base
result = (
    result
    .faces('>Y')
    .workplane(centerOption='CenterOfMass')
    .rect(pillar_length, pillar_width)
    .extrude(pillar_height)
)
result.val().exportStl("MCTS_with_Const.stl")