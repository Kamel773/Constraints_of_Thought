import cadquery as cq
length = 1.5
width = 0.52105
height = 0.15789
semicircle_diameter = 1.701232
prism = cq.Workplane("XY").box(length, width, height)
# The semi-circle is to be cut through one of the long side faces, centered along the length and width at mid-height
# We'll choose the face at Y = -width/2 (one of the long sides)
# The semi-circle profile will be sketched on a plane offset to that face and extruded through the prism
# The center of the semi-circle sits on the face, at the midpoint along X and Z axes
center_x = 0
center_y = -width/2  # face to cut through
center_z = 0  # mid-height (since the profile will be extruded through the height)
# Make a workplane on the side face
profile = (
    cq.Workplane("YZ")
    .transformed(rotate=(0,0,0), offset=(center_x, center_y, center_z))
    .center(0, 0)
    .moveTo(0, 0)
    .radiusArc((semicircle_diameter/2, 0), semicircle_diameter/2)
    .radiusArc((0, 0), semicircle_diameter/2)
    .close()
)
# Extrude the semi-circular profile through the width of the prism (past the part)
cut_length = length + 0.2  # ensure full cut through the prism
cut = profile.extrude(cut_length, both=True)
result = prism.cut(cut)
result.val().exportStl("MCTS_with_Const.stl")