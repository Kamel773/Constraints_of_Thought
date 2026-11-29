import cadquery as cq

# Dimensions
main_length = 0.75      # X direction
main_height = 0.3       # Y direction
main_width = 0.015      # Thickness (Z direction)
ext_width = 0.15        # Extension width (along X at top)
ext_height = main_width # Extension thickness (along Y)

# Start with a 2D sketch of the L shape
result = (
    cq.Workplane("XY")
    # Draw the L shape as a closed wire
    .moveTo(0, 0)
    .lineTo(main_length, 0)
    .lineTo(main_length, main_height)
    .lineTo(main_length - ext_width, main_height)
    .lineTo(main_length - ext_width, main_height + ext_height)
    .lineTo(0, main_height + ext_height)
    .close()
    .extrude(main_width)
)

# Export as STL
result.val().exportStl("CoT.stl")