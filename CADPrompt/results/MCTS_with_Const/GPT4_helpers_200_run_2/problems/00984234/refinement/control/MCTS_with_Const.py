import cadquery as cq

main_length = 0.982759
main_width = 0.124138
extrude_height = 0.827586
cutout_length = 0.444828
cutout_width = main_width

wp = cq.Workplane('XY')
profile = (
    wp.rect(main_length, main_width)
      .rect(cutout_length, cutout_width).translate((-(main_length/2)+(cutout_length/2), -(main_width/2)+(cutout_width/2), 0))
      .rect(cutout_length, cutout_width).translate(((main_length/2)-(cutout_length/2), -(main_width/2)+(cutout_width/2), 0))
)
# The above creates a single profile with main rectangle, then overlays two rectangles at correct corners.
# Now, use cutBlind to cut these from the main shape.
main_sketch = cq.Workplane('XY').rect(main_length, main_width)
main_solid = main_sketch.extrude(extrude_height)

# Subtract left cutout
left_cutout = cq.Workplane('XY').center(-main_length/2 + cutout_length/2, -main_width/2 + cutout_width/2).rect(cutout_length, cutout_width).extrude(extrude_height)
main_solid = main_solid.cut(left_cutout)
# Subtract right cutout
right_cutout = cq.Workplane('XY').center(main_length/2 - cutout_length/2, -main_width/2 + cutout_width/2).rect(cutout_length, cutout_width).extrude(extrude_height)
result = main_solid.cut(right_cutout)

result = result.translate((0, 0, 0.077586))

result.val().exportStl("MCTS_with_Const.stl")
