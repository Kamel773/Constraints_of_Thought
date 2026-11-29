import cadquery as cq

# Dimensions
main_length = 0.75      # Length of the long vertical part
main_width = 0.015      # Thickness of bracket
main_height = 0.3       # Height of the vertical part
ext_width = 0.15        # Width of top extension
ext_height = main_width # The extension is as thick as the bracket

# Start a 2D sketch on the XY plane
result = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(main_length, 0)               # Bottom edge of main body
    .lineTo(main_length, main_width)      # Up to top face (thickness)
    .lineTo(ext_width, main_width)        # Left to start of vertical part
    .lineTo(ext_width, main_height)       # Up to top of vertical part
    .lineTo(0, main_height)               # Left along top
    .close()                             # Back to (0,0)
    .extrude(main_width)                  # Extrude thickness
)

result.val().exportStl("CoT_RS.stl")