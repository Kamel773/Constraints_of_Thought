import cadquery as cq

length = 1.5
width = 0.40625
height = 0.023438
hole_diameter = 0.046875
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228

# Removed centerOption argument, as 'center' is not a valid value
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
    .faces('>Z')
    .workplane()  # default centers on face
    .transformed(offset=(0, 0, -height / 2))
    .cut(
        cq.Workplane('XY')
        .center(side_padding + hole_diameter / 2, width / 2)
        .circle(hole_diameter / 2)
        .extrude(height * 2)
    )
    .cut(
        cq.Workplane('XY')
        .center(length - right_padding - hole_diameter / 2, width_padding + hole_diameter / 2)
        .circle(hole_diameter / 2)
        .extrude(height * 2)
    )
    .cut(
        cq.Workplane('XY')
        .center(length - left_padding - hole_diameter / 2, width - width_padding - hole_diameter / 2)
        .circle(hole_diameter / 2)
        .extrude(height * 2)
    )
    .translate((0, 0, height / 2))
)

result.val().exportStl('CTP.stl')