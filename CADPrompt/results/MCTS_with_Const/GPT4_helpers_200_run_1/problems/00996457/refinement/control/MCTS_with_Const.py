import cadquery as cq

R_main = 0.489821
R_cut = 0.319623
center_offset = 0.260308
extrude_height = 0.006808

center1 = (-center_offset / 2, 0)
center2 = (center_offset / 2, 0)

wp = cq.Workplane('XY')
wp = wp.moveTo(*center1).circle(R_main).moveTo(*center2).circle(R_main)
wp = wp.moveTo(*center1).circle(R_cut).moveTo(*center2).circle(R_cut)

result = wp.extrude(extrude_height)

result.val().exportStl("MCTS_with_Const.stl")