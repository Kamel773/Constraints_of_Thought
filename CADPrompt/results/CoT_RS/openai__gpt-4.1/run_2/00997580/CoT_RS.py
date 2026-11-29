import cadquery as cq

# Define base dimensions
length = 1.125
width = 1.5
height = 0.06

# Define slot dimensions
slot_length = 0.3825
slot_width = 0.7575
slot_depth = 0.03  # less than height

# Create the base rectangular solid
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Create the slot on the top face, centered
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(slot_length, slot_width)
    .cutBlind(-slot_depth)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")