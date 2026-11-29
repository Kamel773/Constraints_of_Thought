import cadquery as cq
# Parameters
cyl_diameter = 0.6
cyl_height = 1.5
cut_length = 0.235  # Along X
cut_width = cyl_diameter  # Along Y
cut_height = 0.292  # Along Z
# Create base cylinder
result = cq.Workplane('XY').circle(cyl_diameter / 2).extrude(cyl_height)
# Position cut so its top face is flush with the cylinder's top, centered in Y, and centered in X
cut_center_x = 0  # Centered on cylinder
cut_center_y = 0  # Centered on cylinder
cut_center_z = cyl_height - (cut_height / 2)
cut_box = cq.Workplane('XY').box(cut_length, cut_width, cut_height).translate((cut_center_x, cut_center_y, cut_center_z))
# Cut the rectangular portion
result = result.cut(cut_box)
# Export to STL
result.val().exportStl("MCTS_with_Const.stl")