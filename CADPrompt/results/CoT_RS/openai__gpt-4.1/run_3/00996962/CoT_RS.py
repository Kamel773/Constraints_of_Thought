import cadquery as cq

# Plate dimensions
plate_length = 1.5
plate_width = 1.0 * 2 / 3 * plate_length  # 1.0 * 2/3 * 1.5 = 1.0 * 1.0 = 1.0 (but description says 1.37143)
# However, per description, width ~1.37143
plate_width = 1.37143
plate_thickness = 0.078171

# Slot (groove) dimensions
slot_length = 0.085714
slot_height = plate_thickness  # The slot spans the plate thickness
slot_offset_from_left = 0.685714

# Create the base plate
result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)

# Calculate the slot center X position
# Since the slot starts at slot_offset_from_left from left, its center is:
slot_center_x = -plate_length/2 + slot_offset_from_left + slot_length/2
slot_center_y = 0  # Centered in width

# Cut the slot (groove)
result = (
    result
    .faces("<X")  # Select the front X face
    .workplane(centerOption="CenterOfBoundBox")
    .center(slot_center_x, slot_center_y)
    .rect(slot_length, slot_height)
    .cutBlind(-plate_width)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")