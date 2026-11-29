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
    .extrude(base_height)
)

# Create the main body, centered above the base
pillar = (
    pillar
    .faces("+Y").workplane(centerOption="CenterOfMass")
    .rect(pillar_length, pillar_width)
    .extrude(pillar_height)
)

# Export as STL
pillar.val().exportStl("ToT.stl")