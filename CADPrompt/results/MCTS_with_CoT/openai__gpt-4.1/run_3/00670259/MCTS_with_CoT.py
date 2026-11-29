import cadquery as cq
outer_side = 0.06
padding = 0.0045
inner_side = outer_side - 2 * padding
height = 0.75
outer = cq.Workplane('XY').rect(outer_side, outer_side).extrude(height)
inner = cq.Workplane('XY').rect(inner_side, inner_side).extrude(height)
pipe = outer.cut(inner)
pipe.val().exportStl('MCTS_with_CoT.stl')