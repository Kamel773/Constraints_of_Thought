import cadquery as cq
# Rectangle base dimensions
length = 0.25
width = 0.75
height = 0.02
# Cylinder parameters
dia = 0.07
rad = dia/2
cyl_height = 0.04
# Create the base rectangle
result = cq.Workplane('XY').box(length, width, height)
# Calculate Y positions for two cylinders placed side by side at one end
cyl_y_spacing = dia + 0.01 # small gap between cylinders
center_y_1 = - (width/2) + rad + 0.01
center_y_2 = center_y_1 + cyl_y_spacing
# Place cylinders on one end (along X = -(length/2) + rad + offset)
cyl_x = -length/2 + rad + 0.01
# Move to top face and sketch two circles, then extrude
result = (result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(cyl_x, center_y_1)
    .circle(rad)
    .center(0, cyl_y_spacing)
    .circle(rad)
    .extrude(cyl_height))
result.val().exportStl("MCTS_with_Const.stl")