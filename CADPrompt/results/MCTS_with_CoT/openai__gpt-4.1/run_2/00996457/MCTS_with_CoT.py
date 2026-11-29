import cadquery as cq
large_radius = 0.489821
small_radius = 0.319623
offset = 0.260308
extrude_height = 0.006808
center1 = (-offset/2, 0)
center2 = (offset/2, 0)
wp = cq.Workplane('XY')
base = wp.moveTo(*center1).circle(large_radius).moveTo(*center2).circle(large_radius).union()
cutouts = cq.Workplane('XY').moveTo(*center1).circle(small_radius).moveTo(*center2).circle(small_radius).union()
profile = base.cut(cutouts)
result = profile.extrude(extrude_height)
result.val().exportStl("MCTS_with_CoT.stl")