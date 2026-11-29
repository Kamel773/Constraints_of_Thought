import cadquery as cq
# Cylinder parameters
cyl_diam = 0.6
cyl_radius = cyl_diam / 2
cyl_height = 1.5
# Rectangular cut parameters
cut_len = 0.235       # along X (length, short dimension)
cut_width = cyl_diam   # along Y (width, matches cylinder diameter)
cut_height = 0.292     # along Z (depth from top)
# Create base cylinder
result = cq.Workplane('XY').circle(cyl_radius).extrude(cyl_height)
# Position of cut: center the box on Y (width) and Z (top of cylinder)
# X (length) is centered on cylinder axis
cut_center_z = cyl_height - cut_height / 2
cut_center_x = 0
cut_center_y = 0
# Create box to cut
cut_box = cq.Workplane('XY').box(cut_len, cut_width, cut_height, centered=(True, True, True)).translate((cut_center_x, cut_center_y, cut_center_z))
# Subtract the rectangle from the cylinder
result = result.cut(cut_box)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")