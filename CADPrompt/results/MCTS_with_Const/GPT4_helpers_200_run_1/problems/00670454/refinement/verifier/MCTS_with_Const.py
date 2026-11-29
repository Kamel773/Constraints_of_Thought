import cadquery as cq
# Checker UNVERIFIED: hole insets. Confirm positions match request.
length = 1.125
width = 1.5
height = 0.039474
d_hole = 0.059211
inset_x = 0.108553
inset_y = 0.098684
# Create the base rectangle on the XY plane, extrude in +Z
result = cq.Workplane('XY').rect(length, width).extrude(height)
# Compute hole centers: from LEFT edge (minimum X), so X = -length/2 + inset_x; Y for top and bottom
x_hole = -length/2 + inset_x
y_hole_top = width/2 - inset_y
y_hole_bottom = -width/2 + inset_y
# Place holes THROUGH the entire height
result = result.faces('>Z').workplane(origin=(0,0,height/2)).pushPoints([
    (x_hole, y_hole_top),
    (x_hole, y_hole_bottom)
]).hole(d_hole, height)
result.val().exportStl('MCTS_with_Const.stl')
