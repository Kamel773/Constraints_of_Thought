import cadquery as cq

base_length = 1.5
base_width = 0.413793
base_height = 0.031034
cutout_length = (base_length - 1.28276) / 2
cutout_width = base_width - 0.31034
fillet_radius = 0.025
cutout_offset_x = (base_length / 2) - (cutout_length / 2)

result = cq.Workplane('XY').box(base_length, base_width, base_height)

for sign in [+1, -1]:
    cutout = (
        cq.Workplane('XY')
        .center(sign * cutout_offset_x, 0)
        .rect(cutout_length, cutout_width)
        .extrude(base_height * 2)
        .edges('|Y')
        .fillet(fillet_radius)
    )
    result = result.cut(cutout)

result.val().exportStl('CoV.stl')