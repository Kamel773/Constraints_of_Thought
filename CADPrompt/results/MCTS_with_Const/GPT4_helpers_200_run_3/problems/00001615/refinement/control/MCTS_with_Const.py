import cadquery as cq
# Revised per feedback:
# - The cut box length (Z, down from top) was too large; set to 0.235 as required.
# - The cut box height (X, width in X direction) was too small; should be 0.292.
# - The cut box width (Y) is the cylinder diameter: 0.6 units.
# - The box must be positioned so its TOP face is flush with the cylinder's top (Z=cylinder_height).
#
# Key: box(length in X, width in Y, height in Z)
cylinder_diameter = 0.6
cylinder_height = 1.5
cut_length = 0.235  # Z axis, vertical, down from top (height of box)
cut_width = cylinder_diameter  # Y axis (span entire cylinder)
cut_height = 0.292  # X axis (rectangular cut width)
# Build base cylinder
result = cq.Workplane('XY').circle(cylinder_diameter/2).extrude(cylinder_height)
# Position the box: centered on X=0, Y=0, with top face at Z=cylinder_height.
# In CadQuery, box is centered by default on its center in all axes.
# To place its top at Z=cylinder_height, move its center to Z = cylinder_height - cut_length/2
box_center_z = cylinder_height - (cut_length / 2)
result = result.cut(
    cq.Workplane('XY')
    .center(0, 0)
    .box(cut_height, cut_width, cut_length, centered=(True, True, False))
    .translate((0, 0, box_center_z))
)
result.val().exportStl("MCTS_with_Const.stl")
