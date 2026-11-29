import cadquery as cq
# Base cylinder parameters
cylinder_diameter = 0.6
cylinder_height = 1.5
# Cut parameters
cut_length = 0.235  # along Z (down from top)
cut_width = cylinder_diameter  # along Y
cut_height = 0.292  # along X (rectangular section width)
# Create cylinder
result = cq.Workplane('XY').circle(cylinder_diameter / 2).extrude(cylinder_height)
# Position the rectangular cut so it starts at the top center, extends down (along Z), spans the entire width (Y) and is centered on X
# The box is created with its center at (0, 0, 0), so we need to move it to align with the cylinder's top face
# The box dimensions: X=cut_height, Y=cut_width, Z=cut_length
# The box should be centered on X=0, Y=0, and its top face at Z=cylinder_height
box_center_z = cylinder_height - (cut_length / 2)
result = result.cut(
    cq.Workplane('XY')
    .center(0, 0)
    .box(cut_height, cut_width, cut_length, centered=(True, True, False))
    .translate((0, 0, box_center_z))
)
result.val().exportStl("MCTS_with_Const.stl")