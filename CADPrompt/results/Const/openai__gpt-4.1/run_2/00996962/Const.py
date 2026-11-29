import cadquery as cq

# Step 1: Define main plate dimensions
plate_length = 1.5
plate_width = 1.37143      # Per explicit value
plate_height = 0.078171

# Step 2: Extrude the rectangle to create the plate
plate = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Step 3: Groove rectangle dimensions
groove_length = 0.085714
# Groove height matches plate height:
groove_height = plate_height

# Step 4: Groove position
# The groove's left edge is 0.685714 from the left edge of the plate (along X)
groove_left_offset = 0.685714
plate_left_edge_x = -plate_length/2
groove_left_edge_x = plate_left_edge_x + groove_left_offset
groove_center_x = groove_left_edge_x + groove_length / 2
groove_center_y = 0  # centered vertically

# Step 5: Subtractively extrude the groove rectangle through the entire plate length (cut in +X)
# Correct selector syntax: must NOT have '<' before the axis; use '-Z' for the bottom face, not '<-Z'
result = (
    plate
    .faces("-Z")  # Corrected selector: use '-Z' instead of '<-Z'
    .workplane(centerOption="CenterOfBoundBox")
    .center(groove_center_x, groove_center_y)
    .rect(groove_length, groove_height)
    .cutBlind(plate_length)  # cut through in +X direction
)

# Export as STL
result.val().exportStl("Const.stl")