import cadquery as cq

# Dimensions for the base
base_length = 1.125
base_width = 1.5
base_height = 0.06

# Dimensions for the slot
slot_length = 0.3825
slot_width = 0.7575
slot_depth = 0.03

# Create the base
result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Create the slot on the top face
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(slot_length, slot_width)
    .cutBlind(-slot_depth)
)

# Export as STL
result.val().exportStl("ToT.stl")