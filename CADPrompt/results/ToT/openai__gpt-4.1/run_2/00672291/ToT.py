import cadquery as cq

# Dimensions
main_length = 0.75   # length of main body
main_width = 0.015   # width (thickness)
main_height = 0.3    # height of main body
ext_width = 0.15     # width of the top extension
ext_height = main_width  # height (thickness) of extension (same as main body's width)

# Start a 2D sketch for the L shape
result = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(main_length, 0)
    .lineTo(main_length, main_width)
    .lineTo(ext_width, main_width)
    .lineTo(ext_width, main_height)
    .lineTo(0, main_height)
    .close()
    .extrude(main_width)
)

result.val().exportStl("ToT.stl")