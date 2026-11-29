import cadquery as cq

main_body_length = 0.75
main_body_width = 0.015
main_body_height = 0.3

top_extension_width = 0.15
top_extension_height = main_body_width  # = 0.015

# Create main body and extrude first
main_body = cq.Workplane('XY').rect(main_body_width, main_body_height).extrude(main_body_length)

# Create top extension and extrude
# The extension should be positioned at the top-middle of the main body
# XY origin is at the lower left of main body after extrusion, so position correctly
extension = (
    cq.Workplane('XY')
    .move(main_body_width / 2 + top_extension_width / 2, main_body_height - top_extension_height / 2)
    .rect(top_extension_width, top_extension_height)
    .extrude(main_body_length)
)

# Union the extruded bodies
result = main_body.union(extension)

# Export as STL
result.val().exportStl('CTP.stl')