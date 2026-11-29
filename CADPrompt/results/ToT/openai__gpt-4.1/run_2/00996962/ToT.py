import cadquery as cq

# Dimensions
plate_length = 1.5
plate_width = 1.37143
plate_height = 0.078171

groove_length = 0.085714  # slot width (along x)
groove_height = plate_height  # slot height (along z)
groove_width = plate_width    # slot passes through the plate (along y)

groove_start_from_left = 0.685714  # distance from left edge to slot start (along x)

# Calculate groove center x position
# Groove is centered height-wise, but placed at specified horizontal offset
# Since groove is a rectangle, its center x will be:
groove_center_x = groove_start_from_left + groove_length / 2 - plate_length / 2  # relative to plate center

groove_center_y = 0  # centered along y

groove_center_z = 0  # centered along z (since groove height == plate height)

# Create plate
result = (
    cq.Workplane('XY')
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Make the groove cutout
result = (
    result
    .faces('>Z')  # top face
    .workplane(centerOption='CenterOfBoundBox')
    .transformed(offset=(groove_center_x, groove_center_y, 0))
    .rect(groove_length, groove_width)
    .cutBlind(-plate_height)  # cut through all
)

# Export as STL
result.val().exportStl("ToT.stl")