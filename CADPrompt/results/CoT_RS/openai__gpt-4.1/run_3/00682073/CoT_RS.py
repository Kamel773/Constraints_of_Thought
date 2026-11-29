import cadquery as cq

# Step 1: Create the base block
base = (
    cq.Workplane("XY")
    .box(0.75, 0.5, 0.75)
)

# Step 2: Create the cutout sketch on the top face
# The cutout rectangle is 0.25 (length) x 0.5 (height), centered on width, aligned with the top edge
# The top face center is at z=+0.75/2=+0.375
# The cutout rectangle needs to be positioned so its bottom edge aligns with the top edge of the block
# We'll position the center of the cutout rectangle at x=0, y=0, z=+0.375
# But, since we want the rectangle aligned to the top edge along the block's length (x-direction),
# we need to move it along x by (0.75-0.25)/2 = 0.25 units toward positive x
cutout = (
    base.faces('>Z')
    .workplane()
    .center(0, 0)
    .center( (0.75 - 0.25)/2, 0 )
    .rect(0.25, 0.5)
    .cutBlind(-0.25)
)

cutout.val().exportStl("CoT_RS.stl")