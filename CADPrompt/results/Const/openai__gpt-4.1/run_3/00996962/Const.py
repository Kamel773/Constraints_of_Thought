import cadquery as cq

# Step 1: Define base plate dimensions
length = 1.5
width = (2/3) * length  # width ≈ 1.0
width = 1.0 * length / 1.5  # Ensure width ≈ 1.0
width = 1.0 * 1.5 / 1.5  # width = 1.0 (from constraint), but also width ≈ 1.37143
# Given width ≈ 1.37143, let's use that value for accuracy
width = 1.37143
height = 0.078171  # plate thickness

# Step 2: Create the base plate by extruding the rectangle
plate = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Step 3: Identify the front (length x height) face for groove placement
# The front face is along the +Y face after extrusion

# Step 4: Define groove dimensions and position
groove_length = 0.085714  # along X (length direction)
groove_height = height    # matches plate height
# Groove starts at 0.685714 from the left edge (X axis)
groove_origin_x = 0.685714
# Groove should be centered vertically on the front face
# The Y coordinate of the front face is at +width/2
# The Z coordinate for the groove's center is at height/2

# Step 5: Sketch the groove rectangle on the front face and cut through the width
# The groove is cut along the width (Y axis), so we need to place the sketch on the front face (Y=+width/2)

grooved_plate = (
    plate
    .faces("+Y")
    .workplane(centerOption="CenterOfMass")
    .center(groove_origin_x - length/2 + groove_length/2, 0)  # Move X so that left edge of groove is at groove_origin_x
    .rect(groove_length, groove_height)
    .cutBlind(-width)  # Cut through the plate along -Y (width)
)

# Step 6: Export the final model
result = grooved_plate
result.val().exportStl("Const.stl")