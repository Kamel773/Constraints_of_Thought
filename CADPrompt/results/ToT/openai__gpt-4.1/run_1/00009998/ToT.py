import cadquery as cq

# Rectangle dimensions
rect_length = 0.333333
rect_width = 0.066667
rect_height = 0.083333

# Cylinder dimensions
cyl_radius = 0.022222
cyl_height = 0.666667

# Make rectangle (extrude from XY plane)
rect = cq.Workplane("XY").box(rect_length, rect_width, rect_height)

# Find the top surface Z height
rect_top_z = rect_height / 2

# Cylinder base position: Place cylinder at one end of the rectangle, centered along width
# Place the center of the cylinder very close (just touching) to one lengthwise edge
cyl_center_x = (rect_length / 2) - cyl_radius  # very close to +X edge
cyl_center_y = 0  # center along width
cyl_center_z = rect_top_z  # on top of the rectangle

# Make the cylinder and position it
cyl = (
    cq.Workplane("XY")
    .center(cyl_center_x, cyl_center_y)
    .workplane(offset=cyl_center_z)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Combine rectangle and cylinder
result = rect.union(cyl)

# Export as STL
result.val().exportStl("ToT.stl")