import cadquery as cq

main_length = 0.636792
main_width = 0.56638
side_length = main_length + 0.113207 * 2
side_width = 0.141509
height = 0.099057
hole_dia = 0.318396

wp = cq.Workplane('XY')

# Build the main rectangle and two side rectangles (no 'center' kwarg)
flat = (
    wp.rect(main_length, main_width)
    .add(wp.rect(side_length, side_width).translate((0, (main_width + side_width) / 2, 0)))
    .add(wp.rect(side_length, side_width).translate((0, -(main_width + side_width) / 2, 0)))
)

solid = flat.extrude(height)

result = solid.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_dia)

result.val().exportStl('CoV.stl')