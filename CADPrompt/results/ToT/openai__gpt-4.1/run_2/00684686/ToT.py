import cadquery as cq

# Dimensions
main_length = 0.231564
main_width = 0.028954
main_height = 0.926255

hole_length = 0.12897
hole_height = 0.479215
hole_offset_bottom = 0.005463

# Create main plate
part = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Calculate the center position for the hole on the XY plane
hole_center_y = 0  # Centered along width
hole_center_x = 0  # Centered along length

# The hole is at the bottom, so its face is on Z=0 + offset
hole_bottom_z = hole_offset_bottom

# Cut the rectangular hole
part = (
    part.faces("<Z")
    .workplane(origin=(0, 0, hole_bottom_z))
    .rect(hole_length, hole_height)
    .cutBlind(-main_height)
)

# Translate the entire part
part = part.translate((-0.050509, -0.014477, 0.286873))

# Export to STL
part.val().exportStl("ToT.stl")