import cadquery as cq

# Dimensions
plate_length = 1.5
plate_width = 1.37143  # As specified
plate_thickness = 0.078171
groove_length = 0.085714
groove_height = plate_thickness
groove_offset_from_left = 0.685714

# Create the base plate
plate = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)

# Calculate the center of the groove
left_edge_x = -plate_length / 2
groove_center_x = left_edge_x + groove_offset_from_left + groove_length / 2

# Cut the groove from the plate using .cut() with a properly positioned groove solid
# Create the groove as a solid and subtract it

groove = (
    cq.Workplane("XY")
    .center(groove_center_x, 0)
    .rect(groove_length, plate_width)
    .extrude(plate_thickness)
)

# Combine groove with plate by cutting the groove solid from plate
result = plate.cut(groove)

# Export to STL
result.val().exportStl("CoT.stl")
