import cadquery as cq
radius = 0.014425
height = 1.5
diameter = 2 * radius
result = cq.Workplane('XY').circle(radius).extrude(height)
if result.solids().size() != 1:
    raise ValueError('Model must contain exactly one solid')
result.val().exportStl('MCTS_with_Const.stl')