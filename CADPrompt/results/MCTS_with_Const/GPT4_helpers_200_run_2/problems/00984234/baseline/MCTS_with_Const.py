import cadquery as cq

# Main rectangle dimensions
main_length = 0.982759
main_width = 0.124138
extrude_height = 0.827586

# Cutout rectangle dimensions
cutout_length = 0.444828
cutout_width = main_width  # Same as main rectangle width

# Center the main rectangle at the origin
sketch = cq.Workplane('XY').rect(main_length, main_width)

# Positions for cutout rectangles (bottom left and bottom right corners)
# The rectangle is centered, so bottom left corner is at (-main_length/2, -main_width/2)
left_cutout_center_x = -main_length/2 + cutout_length/2
right_cutout_center_x = main_length/2 - cutout_length/2
cutout_center_y = -main_width/2 + cutout_width/2

# Cut left bottom corner
sketch = sketch.pushPoints([(left_cutout_center_x, cutout_center_y)]).rect(cutout_length, cutout_width)
# Cut right bottom corner
sketch = sketch.pushPoints([(right_cutout_center_x, cutout_center_y)]).rect(cutout_length, cutout_width)

# Extrude the profile
result = sketch.extrude(extrude_height)

# The object is centered in XY. To adjust position: center in X, center in Y, move up in Z by 0.077586 units.
result = result.translate((0, 0, 0.077586))

result.val().exportStl("MCTS_with_Const.stl")