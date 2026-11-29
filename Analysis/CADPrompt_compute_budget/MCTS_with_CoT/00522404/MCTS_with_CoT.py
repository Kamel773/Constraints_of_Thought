import cadquery as cq

# Dimensions
base_length = 0.307377
base_width = 0.307377
base_height = 0.012295
pillar_length = 0.307377
pillar_width = 0.184426
pillar_height = 0.737705

# Create square base on XZ ("XZ" plane in CadQuery is "XZ")
base = (
    cq.Workplane("XZ")
    .center(0, 0)
    .rect(base_length, base_width)
    .extrude(base_height, both=False, combine=True)
)

# Sketch rectangle for main pillar body, centered on top of the base
pillar = (
    base.faces(">Y")
    .workplane(centerOption="CenterOfMass")
    .center(0, 0)
    .rect(pillar_length, pillar_width)
    .extrude(pillar_height, both=False, combine=True)
)

pillar.val().exportStl("MCTS_with_CoT.stl")