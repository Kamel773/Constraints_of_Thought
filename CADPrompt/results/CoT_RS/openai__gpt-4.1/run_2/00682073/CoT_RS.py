import cadquery as cq

# Step 1: Create base rectangular block
result = (
    cq.Workplane("XY")
    .box(0.75, 0.5, 0.75, centered=(True, True, False))
)

# Step 2: Cut the central rectangle to form the 'U' shape
# The cutout is 0.25 (length) x 0.5 (width), positioned at the center, aligned with the top face
cutout = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(0.25, 0.5)
    .extrude(-0.25)
)

# Move the cutout sketch to the top face of the block
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .center(0, 0)
    .rect(0.25, 0.5)
    .cutBlind(-0.25)
)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")
