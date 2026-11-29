import cadquery as cq

# Step 1: Create the main block
length = 0.75
width = 0.5
height = 0.75
main_block = cq.Workplane("XY").box(length, width, height)

# Step 2: Define the cutout rectangle's size and position
cutout_length = 0.25
cutout_width = width  # 0.5, same as the main block's width
cutout_height = 0.25  # depth of cutout

# The top face of the block is at Z = height / 2
# Center the cutout along X, fully spans Y, aligns with top
# For positioning, move to the top face and center X
result = (
    main_block
    .faces(">Z").workplane(centerOption="CenterOfMass")
    .center(0, 0)  # Centered along X
    .rect(cutout_length, cutout_width, centered=True)
    .cutBlind(-cutout_height)
)

# Export as STL
result.val().exportStl("CoT.stl")