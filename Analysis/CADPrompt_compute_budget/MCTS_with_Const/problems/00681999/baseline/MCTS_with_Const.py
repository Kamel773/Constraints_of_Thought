import cadquery as cq
rect_w = 0.75
rect_h = 0.5
cutout_sz = 0.25
cutout_top_y = rect_h / 2
profile = cq.Workplane('XY').rect(rect_w, rect_h).extrude(0.25)
result = profile.faces('>Z').workplane().center(0, cutout_top_y - cutout_sz / 2).rect(cutout_sz, cutout_sz).cutBlind(-0.26)
result.val().exportStl("MCTS_with_Const.stl")