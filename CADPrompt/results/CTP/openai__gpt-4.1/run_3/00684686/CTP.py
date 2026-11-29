import cadquery as cq

plate_length = 0.231564
plate_width = 0.028954
plate_height = 0.926255
hole_length = 0.12897
hole_height = 0.479215
hole_bottom_offset = 0.005463
translation_x = -0.050509
translation_y = -0.014477
translation_z = 0.286873

# The 'box' method does not take a 'center' argument in cadquery v2+
# The box is centered by default.
plate = cq.Workplane('XY').box(plate_length, plate_width, plate_height)

hole_center_z = -plate_height / 2 + hole_bottom_offset + hole_height / 2

result = (
    plate
    .faces('>Y')
    .workplane()  # Removed invalid centerOption argument
    .center(0, hole_center_z)
    .rect(hole_length, hole_height)
    .cutBlind(-plate_width * 2)
    .translate((translation_x, translation_y, translation_z))
)

result.val().exportStl('CTP.stl')