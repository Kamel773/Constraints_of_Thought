import cadquery as cq

# Dimensions
rect_length = 0.333333
rect_width = 0.066667
rect_height = 0.083333
cyl_radius = 0.022222
cyl_height = 0.666667

# Create the rectangular base
base = cq.Workplane('XY').box(rect_length, rect_width, rect_height, centered=(True, True, False))

# Calculate cylinder's center position: near one short edge (width), centered along length
# Place cylinder so its base sits exactly on top of the rectangle
cyl_x = 0  # center along length
cyl_y = (rect_width / 2) - cyl_radius  # very close to positive Y edge
cyl_z = rect_height  # base of cylinder sits on top of the rectangle

# Create the cylinder
cylinder = cq.Workplane('XY').transformed(offset=(cyl_x, cyl_y, cyl_z)).circle(cyl_radius).extrude(cyl_height)

# Fuse the cylinder to the base
result = base.union(cylinder)

# Export the result
result.val().exportStl("MCTS_with_CoT.stl")