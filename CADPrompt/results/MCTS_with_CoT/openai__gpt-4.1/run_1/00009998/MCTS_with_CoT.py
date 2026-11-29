import cadquery as cq
# Dimensions
rect_length = 0.333333
rect_width = 0.066667
rect_height = 0.083333
cyl_radius = 0.022222
cyl_height = 0.666667
# Create the extruded rectangle
rect = cq.Workplane('XY').rect(rect_length, rect_width).extrude(rect_height)
# Calculate position for the cylinder (on top surface, near one short edge)
cyl_x = -rect_length/2 + cyl_radius
cyl_y = 0
cyl_z = rect_height
# Create and combine the cylinder
cylinder = cq.Workplane('XY').center(cyl_x, cyl_y).workplane(offset=cyl_z).circle(cyl_radius).extrude(cyl_height)
result = rect.union(cylinder)
result.val().exportStl("MCTS_with_CoT.stl")