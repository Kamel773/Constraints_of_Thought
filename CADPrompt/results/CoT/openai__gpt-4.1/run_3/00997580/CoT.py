import cadquery as cq

# Dimensions for the base object
base_length = 1.125  # X direction
base_width = 1.5     # Y direction
base_height = 0.06   # Z direction

# Dimensions for the slot
slot_length = 0.3825  # X direction
slot_width = 0.7575   # Y direction
slot_depth = 0.03     # Z direction (slot depth < base_height)

# Step 1: Create the base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Step 2: Create the slot on the top face (centered)
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(slot_length, slot_width)
    .cutBlind(-slot_depth)
)

# Export to STL
result.val().exportStl("CoT.stl")
