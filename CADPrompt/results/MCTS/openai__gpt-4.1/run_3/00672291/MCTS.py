import cadquery as cq

# Dimensions
main_length = 0.75       # Length of the horizontal leg
main_height = 0.3        # Height of the vertical leg
main_width = 0.015       # Thickness of both legs
ext_width = 0.15         # Width of the top extension
ext_height = main_width  # Height (thickness) of the top extension (same as main width)
ext_depth = main_width   # Extrusion depth for all (main body and extension)

# Sketch the L-shaped profile with extension
# We'll build the L-shape in the X-Y plane, extrude along Z
# Start at the bottom-left of the vertical leg, move up, then right (vertical leg),
# then bottom and right (horizontal leg), then up for the extension, then back.

result = (
    cq.Workplane("XY")
    .moveTo(0, 0)  # Start at bottom-left of vertical leg
    .lineTo(0, main_height)  # Up vertical leg
    .lineTo(main_width, main_height)  # Right, top of vertical leg
    .lineTo(main_width, main_height + ext_height)  # Up, start extension
    .lineTo(main_width + ext_width, main_height + ext_height)  # Right (top of extension)
    .lineTo(main_width + ext_width, main_height)  # Down to top of vertical leg
    .lineTo(main_length, main_height)  # Right, top of horizontal leg
    .lineTo(main_length, main_height - main_width)  # Down, thickness of horizontal leg
    .lineTo(main_width, main_height - main_width)  # Left, below vertical leg top
    .lineTo(main_width, 0)  # Down to bottom of vertical leg
    .close()
    .extrude(main_width)
)

result.val().exportStl("MCTS.stl")