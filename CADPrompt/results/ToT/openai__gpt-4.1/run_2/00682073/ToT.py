import cadquery as cq

# Step 1: Create the base rectangle and extrude
base = (
    cq.Workplane("XY")
    .rect(0.75, 0.5)
    .extrude(0.75)
)

# Step 2: Position the smaller rectangle for the cutout
# The small rectangle is 0.25 x 0.5, centered in X, aligned with the top face (Y=+0.25)
# The bottom of the base block is at Z=0, top at Z=0.75
cutout = (
    base.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .center(0, 0)  # Center in X
    .rect(0.25, 0.5)
    .cutBlind(-0.25)
)

# Export as STL
cutout.val().exportStl("ToT.stl")