import cadquery as cq

# Plate dimensions
plate_length = 0.231564
plate_width = 0.028954
plate_height = 0.926255

# Hole dimensions (approx 1/4th the size in length, and specified height)
hole_length = 0.12897
hole_height = 0.479215
hole_offset_bottom = 0.005463

# Create main plate
plate = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Calculate the center position for the hole on the XY plane
# Hole is centered along X (length), and along Y (width)
# The hole's bottom is offset from the plate's bottom face by hole_offset_bottom
hole_center_x = 0  # Centered
hole_center_y = 0  # Centered
hole_center_z = -(plate_height / 2) + hole_offset_bottom + (hole_height / 2)

# Make the rectangular hole (cut)
plate_with_hole = (
    plate.faces("<Z")  # Select the bottom face
    .workplane(centerOption="CenterOfBoundBox")
    .center(hole_center_x, hole_center_y)
    .rect(hole_length, plate_width + 1e-4)  # Ensure hole passes through all width
    .extrude(-hole_height, combine=True, both=False, clean=True)
)

# Move the part as specified
final_part = plate_with_hole.translate((-0.050509, -0.014477, 0.286873))

# Export as STL
final_part.val().exportStl("ToT.stl")