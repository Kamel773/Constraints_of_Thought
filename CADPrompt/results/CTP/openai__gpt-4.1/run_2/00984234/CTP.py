import cadquery as cq

length = 0.982759
width = 0.124138
cut_length = 0.444828
extrude_height = 0.827586
height_offset = 0.077586

# Create main rectangle and immediately extrude it to create a solid
main_rect = cq.Workplane('XY').rect(length, width).extrude(extrude_height)

# Create cutouts as extruded solids positioned at correct locations
cut_left = (
    cq.Workplane('XY')
    .center(cut_length/2 - length/2, 0)
    .rect(cut_length, width)
    .extrude(extrude_height + 2)  # slightly larger to ensure full cut
)

cut_right = (
    cq.Workplane('XY')
    .center(length/2 - cut_length/2, 0)
    .rect(cut_length, width)
    .extrude(extrude_height + 2)
)

# Cut the cutouts from the main solid
result = (
    main_rect
    .cut(cut_left)
    .cut(cut_right)
    .translate((0, -width/2, height_offset))
)

result.val().exportStl('CTP.stl')