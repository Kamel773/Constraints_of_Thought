import cadquery as cq

# Parameters
dim_length = 1.5
width = 1.37143
plate_height = 0.078171
slot_length = 0.085714
slot_height = plate_height
slot_x_start = 0.685714  # Distance from left edge to slot's left edge

# Step 1: Create the base plate as a rectangle
plate = (
    cq.Workplane("XY")
    .rect(dim_length, width)
    .extrude(plate_height)
)

# Step 2: Sketch the slot rectangle on the front (XY) face
# The slot is vertically centered (spanning full plate height), starts at slot_x_start from left edge
# The origin (0,0) is at the center of the plate, so we need to compute the slot's center relative to the plate's center
slot_center_x = -dim_length / 2 + slot_x_start + slot_length / 2
slot_center_y = 0  # Centered vertically

slot = (
    plate.faces("<X")  # Select the front (XY) face at min X
    .workplane(centerOption="CenterOfMass")
    .center(slot_center_x, slot_center_y)
    .rect(slot_length, slot_height)
    .cutBlind(-dim_length)  # Cut through the entire length of the plate
)

# Export the result
slot.val().exportStl("Const.stl")