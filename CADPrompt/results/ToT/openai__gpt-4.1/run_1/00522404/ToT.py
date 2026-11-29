import cadquery as cq

# Dimensions
dx = 0.307377  # Length (X)
dz = 0.307377  # Width (Z) (base)
base_height = 0.012295
body_width = 0.184426  # Width (Z) (body)
body_height = 0.737705

# Create square base on X-Z, extrude along Y
pillar = (
    cq.Workplane("XZ")
    .rect(dx, dz)
    .extrude(base_height)
    # Move to top of base, center
    .faces("+Y").workplane(centerOption="CenterOfMass")
    .rect(dx, body_width)
    .extrude(body_height)
)

pillar.val().exportStl("ToT.stl")