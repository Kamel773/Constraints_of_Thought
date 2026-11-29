import cadquery as cq

# Dimensions
main_length = 0.75       # Length of the main body
main_width = 0.015       # Width (extrusion) of the main body
main_height = 0.3        # Height of the main body
top_ext_width = 0.15     # Width (horizontal length) of the top extension
top_ext_height = main_width  # Height (vertical thickness) of the top extension

# Start a 2D sketch on the XY plane
result = (
    cq.Workplane('XY')
    # Draw the L shape as a polyline
    .polyline([
        (0, 0),
        (main_length, 0),
        (main_length, top_ext_width),
        (top_ext_height, top_ext_width),
        (top_ext_height, main_height),
        (0, main_height),
        (0, 0)
    ])
    .close()
    # Extrude the L shape to form the 3D bracket (width direction)
    .extrude(main_width)
)

result.val().exportStl("CoT.stl")