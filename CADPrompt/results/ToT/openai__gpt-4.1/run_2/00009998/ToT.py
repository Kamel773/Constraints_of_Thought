import cadquery as cq

# Rectangle dimensions
length = 0.333333
width = 0.066667
rect_height = 0.083333

# Cylinder dimensions
cyl_radius = 0.022222
cyl_height = 0.666667

# Create the extruded rectangle (block)
block = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(rect_height)
)

# Position to place the cylinder: very close to one end, centered on width
# Let's place the cylinder's center at one end along the X-axis, centered in Y
cyl_center_x = (length / 2) - (cyl_radius * 1.02)  # slightly inside the edge
cyl_center_y = 0
cyl_base_z = rect_height  # on top of the rectangle

# Create the cylinder
cylinder = (
    cq.Workplane("XY")
    .transformed(offset=(cyl_center_x, cyl_center_y, cyl_base_z))
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Combine block and cylinder
result = block.union(cylinder)

# Export as STL
result.val().exportStl("ToT.stl")