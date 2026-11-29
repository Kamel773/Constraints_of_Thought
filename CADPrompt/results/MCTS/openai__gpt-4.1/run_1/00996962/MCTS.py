import cadquery as cq

# Dimensions
plate_length = 1.5
plate_width = 1.37143
plate_height = 0.078171

groove_length = 0.085714  # along X (horizontal direction)
groove_height = plate_height  # groove spans the plate height

groove_left_from_plate_left = 0.685714
# Groove's X center position (from the origin at plate's center):
groove_center_x = (
    -plate_length/2 + groove_left_from_plate_left + groove_length/2
)
groove_center_y = plate_width/2  # Front face (positive Y)
groove_center_z = 0  # Centered vertically

# 1. Create the base plate
plate = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# 2. Cut the slotted groove
result = (
    plate
    .faces(">Y")  # Select the front face (positive Y)
    .workplane(centerOption="CenterOfMass")
    .center(groove_center_x, 0)
    .rect(groove_length, groove_height)
    .cutBlind(-plate_width)  # Cut through the plate width
)

# Export as STL
result.val().exportStl("MCTS.stl")