import cadquery as cq
outer_length = 1.5
outer_width = 1.5
inside_padding = 0.17649
height = 0.00265
inner_length = outer_length - 2 * inside_padding
inner_width = outer_width - 2 * inside_padding
# Create the outer square as a solid by extruding
outer_square = cq.Workplane('XY').rect(outer_length, outer_width).extrude(height)
# Create the inner square as a solid by extruding
inner_square = cq.Workplane('XY').rect(inner_length, inner_width).extrude(height)
# Cut the inner solid from the outer solid
frame = outer_square.cut(inner_square)
frame.val().exportStl('MCTS_with_CoT.stl')