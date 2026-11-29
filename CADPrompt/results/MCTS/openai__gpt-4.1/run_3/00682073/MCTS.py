import cadquery as cq

# Step 1: Create the base rectangle (0.75 x 0.5) on the XY plane
result = (
    cq.Workplane("XY")
    .rect(0.75, 0.5)
    .extrude(0.75)
)

# Step 2: Create the cutout rectangle (0.25 x 0.5) on the top face
# The cutout is centered along the width (Y), and aligned with the front edge (X = -0.75/2)
cutout_length = 0.25
cutout_width = 0.5
block_length = 0.75
block_width = 0.5
block_height = 0.75

# The center X position of the cutout: -block_length/2 + cutout_length/2 (aligned with front edge)
cutout_center_x = -block_length/2 + cutout_length/2
cutout_center_y = 0  # Centered along width

result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_length, cutout_width)
    .cutBlind(-0.25)
)

# Export as STL
result.val().exportStl("MCTS.stl")