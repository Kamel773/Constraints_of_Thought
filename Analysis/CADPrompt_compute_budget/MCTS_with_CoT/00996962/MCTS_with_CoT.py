import cadquery as cq

# Parameters
plate_length = 1.5
plate_width = 1.37143
plate_height = 0.078171

groove_length = 0.085714
groove_height = plate_height
# Groove position: left edge is 0.685714 units from left edge of plate
# The front face is the YZ face at x = plate_length/2

groove_left_offset = 0.685714

groove_center_x_on_face = -plate_length/2 + groove_left_offset + groove_length/2

groove_center_y_on_face = 0  # Centered vertically on the face

# Create the main plate
plate = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Make the groove sketch on the front face (positive X face)
plate_with_groove = (
    plate
    .faces("+X")
    .workplane(centerOption="CenterOfBoundBox")
    .center(groove_center_y_on_face, groove_center_x_on_face)
    .rect(groove_height, groove_length)
    .cutBlind(-plate_width)
)

plate_with_groove.val().exportStl("MCTS_with_CoT.stl")