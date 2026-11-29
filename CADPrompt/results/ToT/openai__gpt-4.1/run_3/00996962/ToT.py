import cadquery as cq

# Plate dimensions
plate_length = 1.5
plate_width = 1.0 * 2/3 * plate_length  # ~1.0 * 2/3 * 1.5 = 1.0 * 1 = 1.0, but use 1.37143 as requested
plate_width = 1.37143
plate_height = 0.078171

# Slot dimensions
slot_length = 0.085714
slot_height = plate_height  # The slot spans the plate height
slot_offset_from_left = 0.685714

# Create the base plate
plate = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# The slot is cut on the front face ("XZ" plane at min Y)
# Center of slot relative to left edge:
slot_center_x = slot_offset_from_left + slot_length / 2 - plate_length / 2  # relative to center

# Create and cut the slot
result = (
    plate.faces(">Y")
    .workplane(centerOption="CenterOfMass")
    .center(slot_center_x, 0)
    .rect(slot_length, slot_height)
    .cutBlind(-plate_width)
)

# Export the result
result.val().exportStl("ToT.stl")