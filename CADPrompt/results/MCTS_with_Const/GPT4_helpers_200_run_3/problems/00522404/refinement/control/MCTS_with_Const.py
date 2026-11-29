import cadquery as cq
# The checker measured the pillar and base as too tall and wide, and the extrusions as too large. This suggests the extrude direction or the workplane normal was wrong (possibly using the wrong axis for the base and pillar extrusions). The base must be 0.307377 x 0.307377 units on XZ (i.e., base in XZ, extrude along Y), and the pillar must be 0.307377 x 0.184426 units on XZ, extruded along Y, starting from the top of the base.
# Base dimensions
base_length = 0.307377  # X
base_width = 0.307377   # Z
base_height = 0.012295  # Y
# Pillar body dimensions
pillar_length = 0.307377  # X
pillar_width = 0.184426   # Z
pillar_height = 0.737705  # Y
# Create the base on XZ, extrude along Y (so use 'XZ' workplane)
result = (
    cq.Workplane('XZ')
    .center(0, 0)
    .rect(base_length, base_width)
    .extrude(base_height)
)
# Now add the pillar, centered, on top of the base
result = (
    result
    .faces('>Y')
    .workplane(centerOption='CenterOfMass')
    .rect(pillar_length, pillar_width)
    .extrude(pillar_height)
)
result.val().exportStl("MCTS_with_Const.stl")
