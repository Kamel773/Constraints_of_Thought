import cadquery as cq
# Define parameters
large_radius = 0.489821
small_radius = 0.319623
offset = 0.260308
thickness = 0.006808
# Positions for centers
center1 = (-(offset/2), 0)
center2 = ((offset/2), 0)
# Start a new 2D workplane
wp = cq.Workplane('XY')
# Draw the two large circles
profile = wp.moveTo(*center1).circle(large_radius).moveTo(*center2).circle(large_radius)
# Draw the two smaller circles for cutouts
profile = profile.moveTo(*center1).circle(small_radius).moveTo(*center2).circle(small_radius)
# Extrude, with holes cut from the base
result = profile.extrude(thickness)
result.val().exportStl("MCTS_with_CoT.stl")