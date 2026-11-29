
import cadquery as cq

# Dimensions of the main plate
plate_length = 0.03547    # X direction
plate_width = 1.27689     # Y direction
plate_height = 0.14188    # Z direction

# Dimensions for the holes
hole_length = 0.03547     # X direction (same as plate length)
hole_width = 0.5677508    # Y direction
hole_height = 0.094585    # Z direction (depth of cut)

# Padding between holes (Y direction)
hole_padding = 0.047292   # Y direction

# Calculate hole positions
# The holes are symmetric along the Y axis. They should not touch each other or the edges.
# Total space used by holes and padding
holes_and_padding = 2 * hole_width + hole_padding
# Remaining space on plate
remaining_space = plate_width - holes_and_padding
# Distance from edge to first hole center along Y
y_offset = remaining_space / 2 + hole_width / 2

# X and Z centers (holes centered in X, and on top face in Z)
hole_x = 0  # centered in X
hole_z = plate_height / 2  # top face

# Start building the main plate (centered at origin)
plate = (
    cq.Workplane("XY")
    .box(plate_length, plate_width, plate_height, centered=(True, True, True))
)

# Create the two holes
hole_centers = [
    (hole_x, y_offset, hole_z),
    (hole_x, -y_offset, hole_z)
]

for center in hole_centers:
    plate = (
        plate.faces(">Z")
        .workplane(centerOption="CenterOfMass")
        .center(center[0], center[1])
        .rect(hole_length, hole_width, centered=(True, True))
        .cutBlind(-hole_height)
    )

# Final translation: center in Z, offset in Y by 0.111555
# (Plate is already centered in Z, so just offset Y)
final_part = plate.translate((0, 0.111555, 0))

# Export to STL
final_part.val().exportStl("CoT_RS.stl")
