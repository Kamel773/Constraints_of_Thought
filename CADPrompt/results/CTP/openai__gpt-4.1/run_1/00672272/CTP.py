import cadquery as cq

rect_length = 0.647727
rect_width = 0.051136
rect_height = 0.025568
square_width = rect_width
square_length = rect_length / 16
square_height = rect_height / 3

# The 'rect' method does not accept 'center' as a keyword argument in CadQuery v2+
# Instead, it accepts a positional argument for centering (default True)
result = (
    cq.Workplane('XY')
    .box(rect_length, rect_width, rect_height)
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .pushPoints([(0, rect_width / 2), (0, -rect_width / 2)])
    .rect(square_length, square_width, True)
    .extrude(square_height)
)

result.val().exportStl('CTP.stl')