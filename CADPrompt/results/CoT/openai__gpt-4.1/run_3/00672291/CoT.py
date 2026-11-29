import cadquery as cq

# Dimensions
main_length = 0.75        # X direction
main_width = 0.015        # Y direction (thickness)
main_height = 0.3         # Z direction
extension_width = 0.15    # X direction of top extension
extension_height = main_width  # Z direction (height of extension is thickness)

# Create the L-shaped 2D profile using a Workplane sketch
l_profile = (
    cq.Workplane('XY')
    .moveTo(0, 0)
    .lineTo(main_length, 0)
    .lineTo(main_length, extension_height)
    .lineTo(extension_width, extension_height)
    .lineTo(extension_width, main_height)
    .lineTo(0, main_height)
    .close()
)

# Extrude the 2D L-profile to create the 3D bracket (width = main_width)
bracket = l_profile.extrude(main_width)

# Export the bracket as STL
bracket.val().exportStl("CoT.stl")