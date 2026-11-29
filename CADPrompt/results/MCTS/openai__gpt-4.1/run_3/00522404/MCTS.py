import cadquery as cq

# Step 1: Sketch the base square on the X-Z plane
base_length = 0.307377
base_width = 0.307377
base_height = 0.012295

# Step 3: Rectangle dimensions for the pillar body
pillar_length = 0.307377  # same as base length
pillar_width = 0.184426   # approximately half the base width
pillar_height = 0.737705

# Create base: square, extruded along Y
pillar = (
    cq.Workplane("XZ")
    .center(0, 0)
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Create pillar body: rectangle, centered, extruded from top face of base
pillar = (
    pillar
    .faces("+Y")
    .workplane(centerOption="CenterOfMass")
    .rect(pillar_length, pillar_width)
    .extrude(pillar_height)
)

# Export to STL
pillar.val().exportStl("MCTS.stl")