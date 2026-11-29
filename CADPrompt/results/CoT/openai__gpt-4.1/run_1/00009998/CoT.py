import cadquery as cq

# Dimensions
rect_length = 0.333333
rect_width = 0.066667
rect_height = 0.083333
cyl_radius = 0.022222
cyl_height = 0.666667

# Create the rectangular base
rect = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Calculate cylinder position: place it on one short edge, centered on width, just at the edge
# The rectangle is centered at the origin. The long axis is X.
# Place cylinder at (x = rect_length/2, y = 0, z = rect_height)
cyl_center_x = rect_length / 2
cyl_center_y = 0
cyl_center_z = rect_height  # on top of the rectangle

# Create the cylinder
cylinder = (
    cq.Workplane("XY")
    .workplane(offset=rect_height)
    .transformed(offset=(cyl_center_x, cyl_center_y, 0))
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Combine the rectangle and cylinder
assembly = rect.union(cylinder)

# Export the model
assembly.val().exportStl("CoT.stl")
