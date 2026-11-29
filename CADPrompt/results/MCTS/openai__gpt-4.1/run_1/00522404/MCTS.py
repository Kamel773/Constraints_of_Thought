import cadquery as cq

# Step 1: Sketch the base square on X-Z plane
base_length = 0.307377
base_width = 0.307377
base_height = 0.012295

pillar_width = 0.184426
pillar_length = 0.307377
pillar_height = 0.737705

# Create the square base
result = (
    cq.Workplane("XZ")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Sketch the smaller rectangle (pillar) on the top face of the base, centered
result = (
    result
    .faces("+Y")
    .workplane(centerOption="CenterOfMass")
    .rect(pillar_length, pillar_width)
    .extrude(pillar_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")