import cadquery as cq

# Step 1: Create the base rectangle and extrude
length = 1.125
width = 1.5
height = 0.06
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 2: Create the centered slot on the top face
slot_length = 0.3825
slot_width = 0.7575
slot_depth = 0.03
result = (
    base.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(slot_length, slot_width)
    .cutBlind(-slot_depth)
)

# Export as STL
result.val().exportStl("CoT.stl")