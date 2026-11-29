import cadquery as cq

# Parameters
length = 0.333333
width = 0.066667
rect_height = 0.083333
cyl_radius = 0.022222
cyl_height = 0.666667

# Step 1: Create extruded rectangle
rect = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(rect_height)
)

# Step 2: Place cylinder on one edge, protruding from top
# We'll place the cylinder centered along the short edge (width), and its base flush with top of rectangle
# Place it near one of the long edges so it is very close to the end ("on one side").
# The center of the cylinder will be offset so the edge of the cylinder aligns with the rectangle's long edge
# The rectangle's top surface is at z = rect_height
# Place cylinder so its side is flush with the rectangle's long edge

# X position: move to the long edge (positive or negative)
cyl_x = (length/2) - cyl_radius  # center of cylinder close to the edge
cyl_y = 0  # centered along width
cyl_z = rect_height  # on top of rectangle

cylinder = (
    cq.Workplane("XY")
    .workplane(offset=cyl_z)
    .center(cyl_x, cyl_y)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Combine
result = rect.union(cylinder)

# Export
result.val().exportStl("CoT.stl")