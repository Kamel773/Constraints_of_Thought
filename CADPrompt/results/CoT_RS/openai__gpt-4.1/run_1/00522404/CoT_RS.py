import cadquery as cq

# Dimensions
base_length = 0.307377
base_width = 0.307377
base_thickness = 0.012295
pillar_length = 0.307377
pillar_width = 0.184426
pillar_height = 0.737705

# Create the square base on the X-Z plane (extrude along Y)
pillar = (
    cq.Workplane("XZ")
    .rect(base_length, base_width, centered=True)
    .extrude(base_thickness)
)

# Create the pillar body, centered, starting from the top of the base
pillar = (
    pillar
    .faces("+Y").workplane(centerOption="CenterOfBoundBox")
    .rect(pillar_length, pillar_width, centered=True)
    .extrude(pillar_height)
)

# Export as STL
pillar.val().exportStl("CoT_RS.stl")
