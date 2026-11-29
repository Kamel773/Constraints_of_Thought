import cadquery as cq

# Dimensions (all in units)
main_length = 0.75   # Length of the main body
main_width = 0.015   # Width (thickness) of the bracket
main_height = 0.3    # Height of the main body
top_extension_width = 0.15 # Width of the top extension
top_extension_height = main_width # Height of top extension equals main body's width

# Start a new workplane
result = (
    cq.Workplane("XY")
    # Draw the L shape as a polyline (counter-clockwise)
    .moveTo(0, 0)
    .lineTo(main_length, 0)
    .lineTo(main_length, main_width)
    .lineTo(top_extension_width, main_width)
    .lineTo(top_extension_width, main_height)
    .lineTo(0, main_height)
    .close()
    # Extrude the profile to make it 3D (thickness = main_width)
    .extrude(main_width)
)

# Export to STL
result.val().exportStl("ToT.stl")