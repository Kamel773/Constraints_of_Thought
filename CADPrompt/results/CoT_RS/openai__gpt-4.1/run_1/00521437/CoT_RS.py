import cadquery as cq

# Dimensions for the main plate
plate_length = 0.03547      # X direction
plate_width = 1.27689       # Y direction
plate_height = 0.14188      # Z direction

# Dimensions for the holes (rectangular cutouts)
hole_length = 0.03547       # X direction (same as plate)
hole_width = 0.5677508      # Y direction
hole_height = 0.094585      # Depth of cut (should be at least plate_height)

# Padding between the two holes and from the edges
hole_padding = 0.047292     # Y direction, spacing between the two holes

# Calculate Y positions for holes (they are symmetric about Y axis, centered on the plate)
holes_total_width = 2 * hole_width + hole_padding

# Ensure the holes don't touch each other or the edges
# The available width for holes and padding is plate_width
remaining_padding = plate_width - holes_total_width
assert remaining_padding > 0, "Holes and padding too large for the plate!"

# The Y-centers of the two holes (relative to the plate's center at (0,0))
hole_y_offset = (hole_width + hole_padding) / 2
hole1_center = -hole_y_offset
hole2_center =  hole_y_offset

# The plate is originally centered at (0,0,0), so we'll translate at the end

# Create the main plate
result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# Cut the two holes
for y_center in [hole1_center, hole2_center]:
    result = (
        result.faces('>Z')
        .workplane(centerOption='CenterOfMass')
        .center(0, y_center)
        .rect(hole_length, hole_width)
        .cutBlind(-hole_height)
    )

# Final translation: offset by 0.111555 in y, and center in z
y_offset = 0.111555
z_offset = -plate_height / 2  # To center in z

result = result.translate((0, y_offset, z_offset))

# Save as STL
result.val().exportStl("CoT_RS.stl")
