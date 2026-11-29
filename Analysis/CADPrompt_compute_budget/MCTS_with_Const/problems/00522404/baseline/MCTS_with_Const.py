import cadquery as cq

# Dimensions
base_length = 0.307377
base_width = 0.307377
base_height = 0.012295
pillar_length = 0.307377
pillar_width = 0.184426
pillar_height = 0.737705

# Create square base on XZ plane (CadQuery's XY is XZ by default for 'box')
result = (
    cq.Workplane("XY")
    .box(base_length, base_height, base_width)
    # Box is centered, so base is centered at origin
    # Now move to top face (Y positive direction) to build pillar
    .faces("+Y").workplane(centerOption="CenterOfMass")
    .rect(pillar_length, pillar_width, centered=True)
    .extrude(pillar_height)
)

result.val().exportStl("MCTS_with_Const.stl")