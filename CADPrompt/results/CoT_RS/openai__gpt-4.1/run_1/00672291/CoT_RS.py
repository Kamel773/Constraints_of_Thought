import cadquery as cq

# Dimensions
main_length = 0.75    # Length of the main body
main_width = 0.015    # Width (thickness) of the main body
main_height = 0.3     # Height of the main body
top_ext_width = 0.15  # Width (length) of the top extension
top_ext_height = main_width  # Height (thickness) of the top extension

# Create an L-shaped 2D profile
result = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(main_length, 0)
    .lineTo(main_length, main_width)
    .lineTo(top_ext_width, main_width)
    .lineTo(top_ext_width, main_height)
    .lineTo(0, main_height)
    .close()
    .extrude(main_width)
)

result.val().exportStl("CoT_RS.stl")