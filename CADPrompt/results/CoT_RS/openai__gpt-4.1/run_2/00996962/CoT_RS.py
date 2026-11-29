import cadquery as cq

# Plate dimensions
plate_length = 1.5
plate_width = 1.0 * 2 / 3 * 1.5  # 1.0 is arbitrary, since width = 2/3 of length
plate_width = 1.37143  # as specified
plate_height = 0.078171

# Groove dimensions
slot_length = 0.085714
slot_height = plate_height  # Groove spans the plate's height

# Groove position: starts at 0.685714 units from left edge
slot_start_from_left = 0.685714
slot_center_x = slot_start_from_left + slot_length / 2 - plate_length / 2  # Relative to plate center
slot_center_y = 0  # Centered in Y

# Step 1: Create the base plate
result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Step 2: Cut the slotted groove
result = (
    result.faces("+X")
    .workplane(centerOption="CenterOfMass")
    .center(slot_center_x, slot_center_y)
    .rect(slot_length, slot_height)
    .cutBlind(-plate_length)  # Cut through the plate
)

# Export to STL
result.val().exportStl("CoT_RS.stl")
