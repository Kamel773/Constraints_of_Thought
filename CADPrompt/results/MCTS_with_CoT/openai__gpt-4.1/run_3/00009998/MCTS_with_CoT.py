import cadquery as cq
# Dimensions
length = 0.333333
width = 0.066667
rect_height = 0.083333
cyl_radius = 0.022222
cyl_height = 0.666667
# Create rectangle base
rect = cq.Workplane('XY').box(length, width, rect_height)
# Calculate cylinder center (very close to one short edge)
cyl_center_x = (length / 2) - (cyl_radius + 1e-5)
cyl_center_y = 0
cyl_base_z = rect_height / 2
# Create and position the cylinder on top of the rectangle
cyl = cq.Workplane('XY').center(cyl_center_x, cyl_center_y).workplane(offset=cyl_base_z).circle(cyl_radius).extrude(cyl_height)
# Union cylinder with rectangle
result = rect.union(cyl)
result.val().exportStl("MCTS_with_CoT.stl")