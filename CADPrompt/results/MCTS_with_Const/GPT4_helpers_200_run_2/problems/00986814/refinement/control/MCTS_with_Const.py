import cadquery as cq
length = 0.25
width = 0.75
height = 0.02
dia = 0.07
rad = dia / 2
cyl_height = 0.04
cyl_gap = 0.01
# Create the base rectangle
result = cq.Workplane('XY').rect(length, width).extrude(height)
# Cylinder positions: on one short end, side by side, with small gap
base_top_z = height
cyl_x = -length / 2 + rad + 0.01
center_y_1 = -width / 2 + rad + 0.01
center_y_2 = center_y_1 + dia + cyl_gap
# Add first cylinder
result = result.faces('>Z').workplane(centerOption='CenterOfMass').center(cyl_x, center_y_1).circle(rad).extrude(cyl_height)
# Add second cylinder
result = result.faces('>Z').workplane(centerOption='CenterOfMass').center(cyl_x, center_y_2).circle(rad).extrude(cyl_height)
result.val().exportStl("MCTS_with_Const.stl")
