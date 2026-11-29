import cadquery as cq

# Step 1: Create the primary rectangular block for the base of the U-shape
length = 0.75
width = 0.5
height = 0.75
main_block = cq.Workplane("XY").box(length, width, height)

# Step 2 & 3: Sketch and position the secondary rectangle for the cutout
# The cutout rectangle is 0.25 (length, X) x 0.5 (height, Y), centered horizontally, aligned to the top face
cutout_length = 0.25
cutout_height = 0.5
cutout_depth = 0.25
# Calculate placement:
x_pos = 0  # Centered on X
# Since the main block is extruded symmetrically, the top face is at +height/2 relative to origin
# To align the cutout to the top, offset along Z by +height/2
z_pos = height / 2 + 1e-6  # small epsilon to ensure the cut starts exactly at the top
# Since we want the cutout centered in Y (width), y_pos = 0

u_shape = (
    main_block
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .center(x_pos, 0)
    .rect(cutout_length, cutout_height, forConstruction=False)
    .cutBlind(-cutout_depth)
)

# Export the resulting solid
u_shape.val().exportStl("Const.stl")