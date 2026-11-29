import cadquery as cq

# Plate dimensions
plate_length = 0.231564
plate_width = 0.028954
plate_height = 0.926255

# Hole dimensions (1/4th the size of the plate)
hole_length = 0.12897
hole_width = 0.479215
# The description says 'height', but for a rectangle sketch, width is the second dimension, so we use it as such

# Space from bottom of plate to bottom of hole
bottom_space = 0.005463

# Create the main plate
plate = (
    cq.Workplane('XY')
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Calculate center position for the hole
# The hole is at the bottom, with a gap, and centered along the width
hole_center_x = 0  # Centered along X
hole_center_y = 0  # Centered along Y
hole_offset_z = bottom_space  # From the bottom face

# Cut the rectangular hole
result = (
    plate.faces('>Z')
    .workplane(origin=(0,0,-plate_height+bottom_space))
    .rect(hole_length, hole_width)
    .cutBlind(- (plate_height - bottom_space))
)

# Translate the result
translated = result.translate((-0.050509, -0.014477, 0.286873))

# Export to STL
translated.val().exportStl("CoT_RS.stl")
