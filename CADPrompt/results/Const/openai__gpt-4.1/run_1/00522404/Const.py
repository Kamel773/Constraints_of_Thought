import cadquery as cq

# Parameters
base_size = 0.307377      # square base: width and length
base_thickness = 0.012295 # height of base
pillar_width = 0.184426   # width of pillar body (X)
pillar_length = 0.307377  # length of pillar body (Z)
pillar_height = 0.737705  # height of pillar body (Y)

# Step 1 & 2: Create and extrude square base on XZ plane
pillar = (
    cq.Workplane("XZ")
    .center(0, 0)
    .rect(base_size, base_size)
    .extrude(base_thickness, both=False)
)

# Step 3 & 4: Sketch smaller rectangle for pillar body, centered, on top face of base
pillar = (
    pillar
    .faces("+Y")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(pillar_width, pillar_length)
    .extrude(pillar_height, both=False)
)

# Export the solid
pillar.val().exportStl("Const.stl")