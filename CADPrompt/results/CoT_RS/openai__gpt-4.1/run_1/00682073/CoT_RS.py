import cadquery as cq

# Step 1: Create the main rectangular block
length = 0.75
width = 0.5
height = 0.75
main_block = cq.Workplane("XY").box(length, width, height)

# Step 2: Create the cutout sketch
cutout_length = 0.25
cutout_width = width  # 0.5, same as block width
cutout_height = 0.25  # amount to cut down

# The cutout is centered on X, aligned at the top face (positive Z)
# Position the cutout rectangle on the top face
cutout = (
    main_block.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(0, 0)  # X=0, Y=0 is already center
    .rect(cutout_length, cutout_width, centered=(True, True))
    .extrude(-cutout_height)
)

# Export to STL
cutout.val().exportStl("CoT_RS.stl")