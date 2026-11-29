import cadquery as cq

# Plate dimensions
plate_length = 1.5
plate_width = 1.0 * 2 / 3 * plate_length  # ~1.37143
plate_height = 0.078171

# Groove dimensions
slot_length = 0.085714
slot_height = plate_height  # Groove spans the plate's height
slot_width = slot_length  # In this context, slot_length refers to width along X

# Slot position calculation
# The slot starts 0.685714 units from the left edge (along X)
slot_x_start = 0.685714
# Center of the slot along X:
slot_x_center = slot_x_start + slot_length / 2

# The plate is centered at (0,0)
# So, left edge of plate is at x = -plate_length/2
# Therefore, actual X position of slot center:
slot_center_x = -plate_length/2 + slot_x_center

# The slot is centered vertically (along Y), so Y = 0

# Create the main plate
plate = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Create the slot (from the front face)
slot = (
    cq.Workplane("XY")
    .workplane(offset=plate_height/2)  # Move to the center of the plate height
    .center(slot_center_x, 0)
    .rect(slot_length, plate_width + 2 * 0.1)  # Ensure slot cuts fully through plate width
    .extrude(-plate_height, combine=False)
)

# Cut the slot from the plate
result = plate.cut(slot)

# Export to STL
result.val().exportStl("CoT_RS.stl")
