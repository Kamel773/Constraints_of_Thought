import cadquery as cq

# Dimensions
plate_length = 1.5
plate_width = 1.0 * 2/3 * 1.5  # 2/3rds of length, approx 1.37143
plate_height = 0.078171

slot_length = 0.085714
slot_height = plate_height
slot_pos_from_left = 0.685714  # From left edge

# Calculate slot center X position (since CQ centers sketches)
slot_center_x = slot_pos_from_left + slot_length/2 - plate_length/2  # Offset from plate center

# Build the plate
result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Cut slot from front face
result = (
    result.faces("<Y")  # Front profile
    .workplane(centerOption="CenterOfBoundBox")
    .center(slot_center_x, 0)
    .rect(slot_length, slot_height)
    .cutBlind(-plate_width)
)

# Export as STL
result.val().exportStl("ToT.stl")