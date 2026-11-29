import cadquery as cq

# Step 1: Define base plate dimensions
length = 1.125
width = 1.5
height = 0.06

# Step 2: Create the base plate
base_plate = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 3: Prepare slot parameters
slot_length = 0.3825
slot_width = 0.7575
slot_depth = 0.03  # Must be less than base plate height

# Step 4: Create the slot on the top face, centered
result = (
    base_plate
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(slot_length, slot_width)
    .cutBlind(-slot_depth)
)

# Save the result as STL
result.val().exportStl("Const.stl")