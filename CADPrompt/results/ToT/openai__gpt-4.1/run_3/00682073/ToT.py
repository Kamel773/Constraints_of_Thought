import cadquery as cq

# Step 1: Create the main rectangular block
base = (
    cq.Workplane("XY")
    .rect(0.75, 0.5)
    .extrude(0.75)
)

# Step 2: Create the cutout sketch on the top face
# The cutout is 0.25 (length) x 0.5 (width), centered, aligned with the top edge
# The top face is at Z=0.75; we want to cut DOWN (negative extrusion)
# The center of the cutout along X: 0 (centered)
# Along Y: the cutout is aligned with the top edge (Y=+0.25)
cutout = (
    base.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(0, 0)  # center X, center Y
    .rect(0.25, 0.5)
    .extrude(-0.25)
)

# Save as STL
cutout.val().exportStl("ToT.stl")