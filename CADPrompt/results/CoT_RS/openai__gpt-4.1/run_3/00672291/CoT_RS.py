import cadquery as cq

# Dimensions
main_length = 0.75    # x direction
main_width = 0.015    # y direction (thickness)
main_height = 0.3     # z direction
extension_width = 0.15 # x direction (top extension)
extension_height = main_width # z direction (height of extension)

# Start a new workplane
result = (
    cq.Workplane("XY")
    # Draw the L-shaped profile as a closed polyline
    .moveTo(0, 0)
    .lineTo(main_length, 0)
    .lineTo(main_length, extension_height)
    .lineTo(extension_width, extension_height)
    .lineTo(extension_width, main_height)
    .lineTo(0, main_height)
    .close()
    .extrude(main_width)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")