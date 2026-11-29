import cadquery as cq
# Rectangle base dimensions
length = 0.25
width = 0.75
height = 0.02
# Cylinder parameters
dia = 0.07
rad = dia / 2
cyl_height = 0.04
# Create the base rectangle (XY plane; Z is up)
result = cq.Workplane('XY').rect(length, width).extrude(height)
# Cylinder positions: next to each other, on one short end (X = -length/2)
cyl_x = -length/2 + rad + 0.01
# Place first cylinder near -width/2 + rad + small offset
y_offset = 0.01
cyl_y_1 = -width/2 + rad + y_offset
cyl_y_2 = cyl_y_1 + dia + 0.01
# Add the two cylinders on top of the base
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(cyl_x, cyl_y_1)
    .circle(rad)
    .center(0, cyl_y_2 - cyl_y_1)
    .circle(rad)
    .extrude(cyl_height)
)
result.val().exportStl("MCTS_with_Const.stl")
