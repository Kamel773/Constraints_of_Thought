import cadquery as cq

# Step 1: Create the base rectangle and extrude
base_length = 0.75
base_width = 0.5
base_height = 0.75

result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Step 2: On the top face, sketch a rectangle for the cutout
cutout_length = 0.25
cutout_width = 0.5  # 'height' here refers to the width along the original block
cutout_depth = 0.25

# The cutout rectangle is centered along the length (X) and flush with the front edge (Y = -base_width/2)
# So, we need to move the workplane origin to the center of the cutout on the top face
center_x = 0  # Centered along X
center_y = - (base_width / 2) + (cutout_width / 2)  # Aligned with front edge

result = (
    result
    .faces("+Z")
    .workplane(origin=(center_x, center_y, base_height))
    .rect(cutout_length, cutout_width)
    .cutBlind(-cutout_depth)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")