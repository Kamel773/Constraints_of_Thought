import cadquery as cq

main_length = 0.982759
main_width = 0.124138
notch_length = 0.444828
notch_width = main_width
extrude_height = 0.827586
translate_y = -main_width / 2
translate_z = 0.077586

# 1. Start with a rectangle and extrude to full height
result = cq.Workplane('XY').rect(main_length, main_width).extrude(extrude_height)

# 2. Cut left notch
result = result.cut(
    cq.Workplane('XY')
    .center(-main_length/2 + notch_length/2, -main_width/2 + notch_width/2)
    .rect(notch_length, notch_width)
    .extrude(extrude_height + 1e-2)
)

# 3. Cut right notch
result = result.cut(
    cq.Workplane('XY')
    .center(main_length/2 - notch_length/2, -main_width/2 + notch_width/2)
    .rect(notch_length, notch_width)
    .extrude(extrude_height + 1e-2)
)

# 4. Final translation
result = result.translate((0, translate_y, translate_z))

# 5. Export to STL
result.val().exportStl('CTP.stl')