import cadquery as cq

# Parameters
R_main = 0.489821
R_cut = 0.319623
center_offset = 0.260308
extrude_height = 0.006808

# Main circle centers
center1 = (-center_offset / 2, 0)
center2 = (center_offset / 2, 0)

# Start sketch: two large overlapping circles
wp = cq.Workplane('XY')
wp = wp.moveTo(*center1).circle(R_main)
wp = wp.moveTo(*center2).circle(R_main)

# Add two smaller circles for cutouts (holes)
wp = wp.moveTo(*center1).circle(R_cut)
wp = wp.moveTo(*center2).circle(R_cut)

# Extrude, automatically handling cutouts
result = wp.extrude(extrude_height)

# Export to STL
result.val().exportStl("MCTS_with_Const.stl")