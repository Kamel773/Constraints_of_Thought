import cadquery as cq

# Dimensions
plate_length = 0.03547     # x-direction
plate_width = 1.27689      # y-direction
plate_height = 0.14188     # z-direction

hole_length = 0.03547      # x-direction (same as plate length)
hole_width = 0.5677508     # y-direction
hole_height = 0.094585     # z-direction (extrude negative)
hole_padding = 0.047292    # y-direction distance between holes

# Calculate positions for hole centers (y-direction)
total_holes_height = 2 * hole_width + hole_padding
# The holes are symmetric about the y-axis, so their centers are at:
hole_y_offset = (hole_width + hole_padding) / 2

# Make the base plate, centered at (0,0,0)
plate = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Cut the two holes (rectangular cuts) directly from the plate
result = (
    plate
    .faces(">Z")  # Select the top face
    .workplane()
    .center(0,  hole_y_offset)
    .rect(hole_length, hole_width)
    .cutBlind(-hole_height)
    .center(0, -2 * hole_y_offset)  # Move to the symmetric hole position
    .rect(hole_length, hole_width)
    .cutBlind(-hole_height)
)

# Translate to center in z and offset in y
y_offset = 0.111555
z_offset = -plate_height / 2
final = result.translate((0, y_offset, z_offset))

# Export as STL
final.val().exportStl("CoT.stl")
