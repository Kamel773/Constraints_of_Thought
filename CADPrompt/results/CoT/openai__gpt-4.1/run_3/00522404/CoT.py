import cadquery as cq

# Base parameters
base_length = 0.307377
base_width = 0.307377
base_height = 0.012295

# Pillar parameters
pillar_length = 0.307377
pillar_width = 0.184426
pillar_height = 0.737705

# Create the base on the XZ plane (centered at origin)
base = (
    cq.Workplane("XZ")
    .rect(base_length, base_width)
    .extrude(base_height, both=False)
)

# Create the pillar body, starting from the top face of the base
pillar = (
    base.faces("+Y")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(pillar_length, pillar_width)
    .extrude(pillar_height, both=False)
)

# Export to STL
pillar.val().exportStl("CoT.stl")