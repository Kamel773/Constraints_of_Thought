import cadquery as cq
# The checker claimed the top rectangular cut measured [0.552065, 0.599908] instead of [0.235, 0.6].
# This suggests the cut box did not extend fully to the cylinder's outer edge, so only a partial cut was made.
# To ensure the cut removes a rectangle with length 0.235 (along X) and width 0.6 (along Y) at the very top center of the cylinder:
# - The cut must be positioned so its Y extents match the cylinder exactly (centered Y, spans -0.3 to +0.3)
# - The cut must be positioned so its X extents fully remove 0.235 width, centered on X=0 (from -0.1175 to +0.1175)
# The cut must start exactly at the cylinder's top face (Z = cyl_height) and extend downwards by cut_height.

cyl_diameter = 0.6
cyl_height = 1.5
cut_length = 0.235  # Along X
cut_width = cyl_diameter  # Along Y
cut_height = 0.292  # Along Z

# Create base cylinder
result = cq.Workplane('XY').circle(cyl_diameter / 2).extrude(cyl_height)

# The box cut should be centered in Y, centered in X, and its TOP face flush with the cylinder's TOP face (Z = cyl_height)
# In CadQuery, box is centered at origin, so to get its top at Z = cyl_height, move it up by (cyl_height - cut_height/2)
cut_center_z = cyl_height - (cut_height / 2)

# Create the rectangular cut box
cut_box = cq.Workplane('XY').box(cut_length, cut_width, cut_height).translate((0, 0, cut_center_z))

# Cut the rectangular portion
result = result.cut(cut_box)

# Export to STL
result.val().exportStl("MCTS_with_Const.stl")
