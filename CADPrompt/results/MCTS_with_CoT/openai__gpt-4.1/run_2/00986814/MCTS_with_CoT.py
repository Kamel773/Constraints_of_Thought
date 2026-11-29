import cadquery as cq
# Create the rectangular base
length = 0.25
width = 0.75
height = 0.02
base = cq.Workplane('XY').rect(length, width).extrude(height)
# Cylinder parameters
cyl_dia = 0.07
cyl_rad = cyl_dia / 2
cyl_height = 0.04
# Position cylinders on one end of the rectangle, side by side near the edge
# Place both cylinders near the 'left' short edge (x = -length/2)
# Place them side by side along the Y axis, centered about Y=0
cyl_offset_x = -length / 2 + cyl_rad + 0.01
cyl_spacing = cyl_dia + 0.01
cyl1_center = (cyl_offset_x, -cyl_spacing/2)
cyl2_center = (cyl_offset_x, cyl_spacing/2)
result = base.faces('>Z').workplane()
result = result.pushPoints([cyl1_center, cyl2_center]).circle(cyl_rad).extrude(cyl_height)
result.val().exportStl("MCTS_with_CoT.stl")