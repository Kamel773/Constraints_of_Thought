import cadquery as cq

# Base dimensions
length = 1.125
width = 1.5
height = 0.06

# Slot dimensions
slot_length = 0.3825
slot_width = 0.7575
slot_depth = 0.03

# Create the base object
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Create the slot on the top face, centered
slot = (
    base.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(slot_length, slot_width)
    .cutBlind(-slot_depth)
)

# Export as STL
slot.val().exportStl("CoT_RS.stl")
