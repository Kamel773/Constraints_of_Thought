import cadquery as cq

# Main body dimensions
main_body_length = 0.75      # X direction (long leg)
main_body_height = 0.3       # Y direction (vertical leg)
main_body_width = 0.015      # Z direction (thickness)

# Top extension dimensions
extension_width = 0.15       # X direction (extension along X)
extension_height = main_body_width  # Y direction (vertical thickness == body width)

# Draw the main rectangle for the body as a wire
l_profile = (
    cq.Workplane("XY")
    .rect(main_body_length, main_body_height)
)

# The extension starts at the top right of the main body
extension_x = main_body_length - extension_width
extension_y = main_body_height  # This is the top edge of main body

# Move to the extension origin and draw rectangle for the top extension
l_profile = (
    l_profile
    .workplane(offset=0)
    .center(extension_x + extension_width / 2, extension_y + extension_height / 2)
    .rect(extension_width, extension_height)
)

# Use .union() to combine the two profiles as solids, then extrude
# Since we want a single profile, we can directly extrude the two rectangles drawn together
bracket = l_profile.extrude(main_body_width)

# Export as STL
bracket.val().exportStl("Const.stl")