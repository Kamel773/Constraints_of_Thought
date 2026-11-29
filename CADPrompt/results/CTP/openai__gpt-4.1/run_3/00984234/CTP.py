import cadquery as cq

main_length = 0.982759
main_width = 0.124138
cutout_length = 0.444828
cutout_width = main_width
extrude_height = 0.827586
translate_x = -main_length / 2
translate_y = -main_width / 2
translate_z = 0.077586

# Create main body
result = cq.Workplane('XY').rect(main_length, main_width).extrude(extrude_height)

# Create first cutout
cut1 = cq.Workplane('XY').moveTo(cutout_length / 2, 0).rect(cutout_length, cutout_width).extrude(extrude_height + 1)

# Create second cutout
cut2 = cq.Workplane('XY').moveTo(main_length - cutout_length / 2 - main_length/2, 0).rect(cutout_length, cutout_width).extrude(extrude_height + 1)

# Combine and cut
result = result.cut(cut1).cut(cut2)

# Translate the resulting shape
result = result.translate((translate_x, translate_y, translate_z))

# Export STL
result.val().exportStl('CTP.stl')