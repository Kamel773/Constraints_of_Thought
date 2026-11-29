import cadquery as cq

# Dimensions
base_length = 0.307377
base_width = 0.307377
base_height = 0.012295
pillar_length = 0.307377
pillar_width = 0.184426
pillar_height = 0.737705

# Create the base
pillar = (
    cq.Workplane("XZ")
    .center(0, 0)
    .rect(base_length, base_width)
    .extrude(base_height, both=False)
)

# Create the pillar body on top of the base
pillar = (
    pillar
    .faces("+Y")
    .workplane(centerOption="CenterOfMass")
    .center(0, 0)
    .rect(pillar_length, pillar_width)
    .extrude(pillar_height, both=False)
)

# Export to STL
pillar.val().exportStl("ToT.stl")