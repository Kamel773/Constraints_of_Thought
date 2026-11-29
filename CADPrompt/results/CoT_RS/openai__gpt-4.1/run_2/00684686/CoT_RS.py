import cadquery as cq

# Plate dimensions
plate_length = 0.231564
plate_width = 0.028954
plate_height = 0.926255

# Hole dimensions (length and height; width equals plate_width)
hole_length = 0.12897
hole_height = 0.479215
hole_width = plate_width

# Space from bottom of plate to bottom of hole
space_bottom = 0.005463

# Calculate position of hole's lower left corner (relative to plate)
hole_x = -(plate_length / 2) + (plate_length - hole_length) / 2  # Centered in X
hole_y = -(plate_width / 2)  # Aligned with Y
hole_z = -(plate_height / 2) + space_bottom  # Offset from bottom surface

# Build the plate
plate = (
    cq.Workplane("XY")
    .box(plate_length, plate_width, plate_height)
)

# Cut the rectangular hole
plate_with_hole = (
    plate.faces("<Z")  # Select bottom face
    .workplane()
    .center(0, 0)
    .rect(hole_length, hole_width)
    .transformed(offset=(0, 0, space_bottom + hole_height / 2))
    .cutBlind(hole_height)
)

# Translate the part as specified
final_part = plate_with_hole.translate((-0.050509, -0.014477, 0.286873))

# Export to STL
final_part.val().exportStl("CoT_RS.stl")
