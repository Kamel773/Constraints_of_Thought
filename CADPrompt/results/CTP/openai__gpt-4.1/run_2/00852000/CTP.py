import cadquery as cq

outer_length = 0.830095
outer_width = 0.830095
outer_height = 0.1703531
inner_length = 0.676879
inner_width = 0.676879
inner_cutout_depth = 0.105467
center_circle_diameter = 0.327945
center_circle_radius = center_circle_diameter / 2
center_circle_height = 0.105467
corner_circle_diameter = 0.25606
corner_circle_radius = corner_circle_diameter / 2
corner_circle_height = 0.094448

# Create outer box
result = (
    cq.Workplane('XY')
    .rect(outer_length, outer_width)
    .extrude(outer_height)
)
# Cut inner rectangle
result = (
    result.faces('>Z')
    .workplane(invert=True)
    .rect(inner_length, inner_width)
    .cutBlind(-inner_cutout_depth)
)
# Add center circle
result = (
    result.faces('<Z')
    .workplane()
    .circle(center_circle_radius)
    .extrude(center_circle_height)
)
# Add corner circles
corner_offset = (outer_length / 2 - corner_circle_radius)
for x in [-corner_offset, corner_offset]:
    for y in [-corner_offset, corner_offset]:
        result = (
            result.faces('>Z')
            .workplane(centerOption='CenterOfMass')
            .center(x, y)
            .circle(corner_circle_radius)
            .extrude(corner_circle_height)
        )

result.val().exportStl('CTP.stl')