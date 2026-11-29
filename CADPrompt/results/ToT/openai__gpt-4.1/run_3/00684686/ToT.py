import cadquery as cq

# Main rectangle dimensions
main_length = 0.231564
main_width = 0.028954
main_height = 0.926255

# Hole rectangle dimensions (~1/4th size, as per description)
hole_length = 0.12897
hole_height = 0.479215  # This is the depth of the hole along Z
# Note: The width of the hole is not specified. Assuming it's the same as main_width for a through-slot.
hole_width = main_width

# Positioning
bottom_gap = 0.005463

# Start by creating the main plate
result = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Calculate position for the bottom face of the hole relative to the solid's bottom
# The hole should start 'bottom_gap' above the base, and its height should be 'hole_height'.
hole_bottom_z = bottom_gap

# Center the hole in X, and Y (since plate is thin, Y offset is 0)
hole_center_x = 0
hole_center_y = 0
hole_center_z = hole_bottom_z + hole_height/2 - main_height/2

# Cut the rectangular hole
result = (
    result.faces('>Z').workplane(origin=(0,0,-main_height/2))
    .center(hole_center_x, hole_center_y)
    .transformed(offset=(0, 0, hole_bottom_z))
    .rect(hole_length, hole_width)
    .cutBlind(-hole_height)
)

# Apply translation to the entire part
result = result.translate((-0.050509, -0.014477, 0.286873))

# Export to STL
result.val().exportStl("ToT.stl")