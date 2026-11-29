import cadquery as cq

# Parameters
plate_length = 1.5
plate_width = 1.37143
plate_thickness = 0.078171

groove_length = 0.085714  # along the plate length
# The groove is as tall as the plate (thickness)
groove_height = plate_thickness

groove_left_offset = 0.685714  # distance from left edge to left edge of groove

# 1. Sketch the base rectangle and extrude to plate
plate = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_thickness)
)

# 2. Positioning the groove rectangle
# The front face is the +Y face (assuming plate extruded upward in Z)
# But since extrude is along Z, the 'front' is one of the XZ faces.
# Let's use the face at y=+plate_width/2 (the 'front' profile as described).
# The slot should be extruded through the plate (cut), so we cut a slot shape through the part.

# Center of groove along X:
# The left edge of groove is at x = -plate_length/2 + groove_left_offset
# The center of the groove is left_edge + groove_length/2
slot_center_x = -plate_length/2 + groove_left_offset + groove_length/2
slot_center_y = plate_width/2 + 1e-6  # Slight offset to ensure selection
slot_center_z = plate_thickness/2  # Centered in thickness

# 3. Cut the slot (groove) through the plate
result = (
    plate
    .faces("+Y")
    .workplane(centerOption="CenterOfMass")
    .center(slot_center_x, 0)
    .rect(groove_length, groove_height)
    .cutBlind(-plate_width)  # Cut through the plate width
)

# Export the result to STL
result.val().exportStl("MCTS.stl")