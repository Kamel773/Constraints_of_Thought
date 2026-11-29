import cadquery as cq

# Dimensions
base_length = 0.307377
base_width = 0.307377
base_height = 0.012295
body_length = 0.307377
body_width = 0.184426
body_height = 0.737705

# Create the square base on the XZ plane
pillar = (
    cq.Workplane('XZ')
    .rect(base_length, base_width)
    .extrude(base_height)  # Removed dir argument
)

# Create the main body: a rectangle of the same length, but narrower width, centered
pillar = (
    pillar
    .faces('>Y')
    .workplane(centerOption="CenterOfBoundBox")
    .rect(body_length, body_width)
    .extrude(body_height)  # Removed dir argument
)

# Export as STL
pillar.val().exportStl("CoT_RS.stl")
