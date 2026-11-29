import cadquery as cq

rect_length = 0.75
rect_width = 0.75
semicircle_diameter = 0.75
semicircle_radius = semicircle_diameter / 2
extrude_height = 0.16071
hole_diameter = semicircle_diameter / 4
hole_radius = hole_diameter / 2

result = (
    cq.Workplane('XY')
    .center(0, semicircle_radius)
    .rect(rect_length, rect_width)
    .center(0, -rect_width / 2 - semicircle_radius)  # corrected typo
    .threePointArc((semicircle_radius, 0), (0, -semicircle_radius))
    .threePointArc((-semicircle_radius, 0), (0, semicircle_radius))
    .close()
    .extrude(extrude_height)
    .faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .transformed(offset=(0, 0, -extrude_height))
    .hole(hole_diameter, depth=extrude_height)
)

result.val().exportStl('CTP.stl')