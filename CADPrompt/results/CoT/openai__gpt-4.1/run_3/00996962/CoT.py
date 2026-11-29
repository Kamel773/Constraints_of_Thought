import cadquery as cq

# Dimensions
plate_length = 1.5
plate_width = 1.0 * 2 / 3 * 1.5  # 2/3 of length = 1.0 * 2/3 * 1.5 = 1.37143
plate_height = 0.078171

groove_length = 0.085714
groove_height = plate_height

groove_offset_from_left = 0.685714  # Distance from left edge to groove start

# Create the plate
plate = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Calculate the X center position of the groove
# Groove starts at groove_offset_from_left from left edge. Its center is:
# left edge: -plate_length/2
# groove_start_x = -plate_length/2 + groove_offset_from_left
# groove_center_x = groove_start_x + groove_length/2
left_edge_x = -plate_length / 2

groove_start_x = left_edge_x + groove_offset_from_left
groove_center_x = groove_start_x + groove_length / 2

groove = (
    cq.Workplane("XY")
    .workplane(offset=plate_height/2)  # Position on mid-plane
    .center(groove_center_x, 0)
    .rect(groove_length, plate_width + 2 * 0.01)  # Make the groove wide enough to pass through
    .extrude(-plate_height, combine=False)
)

# Subtract groove from plate
result = plate.cut(groove)

# Export to STL
result.val().exportStl("CoT.stl")
