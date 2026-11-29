import cadquery as cq

# Parameters
base_length = 0.307377
base_width = 0.307377
base_thickness = 0.012295
pillar_length = 0.307377
pillar_width = 0.184426
pillar_height = 0.737705

# 1. Create the square base on XZ plane at origin
base = (
    cq.Workplane("XZ")
    .center(0, 0)
    .rect(base_length, base_width, centered=True)
    .extrude(base_thickness)
)

# 2 & 3. Sketch the pillar rectangle on the top face of the base
pillar = (
    base
    .faces("+Y")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(pillar_length, pillar_width, centered=True)
    .extrude(pillar_height)
)

# Export the result
pillar.val().exportStl("Const.stl")