import cadquery as cq

large_len = 0.416808
large_wid = 0.033235
large_height = 0.75
small_len = 0.211685
small_wid = 0.065736
small_height = 0.411987
padding = 0.0065309

large_rect = cq.Workplane("XY").rect(large_len, large_wid).extrude(large_height)

small_rect = cq.Workplane("XY").rect(small_len, small_wid).extrude(small_height)
small_rect = small_rect.rotate((0,0,0), (0,0,1), 90)
small_rect = small_rect.translate(( (large_wid/2) + (small_wid/2), 0, -large_height/2 + padding + small_height/2 ))

result = large_rect.union(small_rect)

result.val().exportStl("MCTS_with_Const.stl")
