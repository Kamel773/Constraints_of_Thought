import cadquery as cq

# Step 1: Define dimensions for the base object
base_length = 1.125
base_width = 1.5
base_height = 0.06

# Step 4: Define slot dimensions (as per constraints)
slot_length = 0.3825
slot_width = 0.7575
slot_depth = 0.03  # Must be less than base_height

# Step 1 & 2: Create the base plate
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Step 3: Select the top face of the base for slot
# Step 4: Sketch the slot, centered on the top face
# Step 5: Cut (negatively extrude) the slot
result = (
    base
    .faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(slot_length, slot_width)
    .cutBlind(-slot_depth)
)

# Export to STL
result.val().exportStl("Const.stl")