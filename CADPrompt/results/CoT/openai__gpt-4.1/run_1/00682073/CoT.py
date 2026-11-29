import cadquery as cq

# Step 1: Create the main rectangular block
result = (
    cq.Workplane("XY")
    .rect(0.75, 0.5)
    .extrude(0.75)
)

# Step 2: Create the cutout rectangle sketch
# The cutout is 0.25 (length) x 0.5 (height), centered horizontally and aligned to the top face
# The center of the original block in X is 0, and its Y runs from -0.25 to +0.25
# So, the cutout's center in X is 0, and in Y is +0.25 - 0.25/2 = +0.125

result = (
    result.faces("+Z")
    .workplane(centerOption='CenterOfMass')
    .center(0, 0.25 - 0.25/2)
    .rect(0.25, 0.5)
    .cutBlind(-0.25)
)

# Export to STL
result.val().exportStl("CoT.stl")