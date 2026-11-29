import cadquery as cq
outer_len = 0.06
outer_wid = 0.06
height = 0.75
padding = 0.0045
inner_len = outer_len - 2 * padding
inner_wid = outer_wid - 2 * padding
wp = cq.Workplane('XY')
outer = wp.rect(outer_len, outer_wid)
pipe = outer.extrude(height).faces('>Z').workplane().rect(inner_len, inner_wid).cutThruAll()
result = pipe
bbox = result.val().BoundingBox()
pass
pass
pass
pass
result.val().exportStl('MCTS_with_Const.stl')
