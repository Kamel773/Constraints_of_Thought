import cadquery as cq

# Dimensions
length = 0.333333
width = 0.066667
rect_height = 0.083333
cyl_radius = 0.022222
cyl_height = 0.666667

# Create the extruded rectangle
rect = cq.Workplane("XY").box(length, width, rect_height)

# Cylinder placement: place at one end of the rectangle, very close to the edge, centered in width
# X position: set to (length/2 - cyl_radius), so it's very close to the positive X edge
# Y position: 0 (centered along width)
# Z position: on top of the rectangle, so base at +rect_height/2
cyl_x = length/2 - cyl_radius
cyl_y = 0
cyl_z = rect_height/2  # Top surface of box

# Create the cylinder and combine
result = rect.union(
    cq.Workplane("XY")
    .center(cyl_x, cyl_y)
    .workplane(offset=cyl_z)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
