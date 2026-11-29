import cadquery as cq

# Parameters
ground_length = 0.307377
ground_width = 0.307377
ground_height = 0.012295
pillar_width = 0.184426
pillar_height = 0.737705

# Create the square base on the X-Z plane, extruded along Y
base = (
    cq.Workplane('XZ')
    .center(0, 0)
    .rect(ground_length, ground_width)
    .extrude(ground_height, both=False)
)

# Create the pillar body, extruded from the top face of the base
pillar = (
    base.faces('>Y')
    .workplane(centerOption='CenterOfMass')
    .rect(ground_length, pillar_width)
    .extrude(pillar_height, both=False)
)

# Save the result as STL
pillar.val().exportStl("CoT.stl")