import cadquery as cq

# Dimensions
plate_length = 1.5
plate_width = 1.37143  # As per the description
plate_thickness = 0.078171

groove_length = 0.085714
# Groove spans the full height (thickness) of the plate
groove_height = plate_thickness
# Groove starts 0.685714 units from the left edge (along X)
groove_x_start = 0.685714

groove_center_x = groove_x_start + groove_length / 2 - plate_length / 2  # Shift relative to center
# The plate is centered at (0, 0), so we need to locate the groove relative to center
# Plate spans -plate_length/2 to +plate_length/2 in X, and -plate_width/2 to +plate_width/2 in Y

# Make the plate
result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)

# Cut the slot from the front face
result = (
    result.faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .center(groove_center_x, 0)
    .rect(groove_length, groove_height)
    .cutBlind(-plate_width)  # Cut through the entire plate in Y direction
)

# Export as STL
result.val().exportStl("CoT.stl")
