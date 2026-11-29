import cadquery as cq

# Parameters
length = 0.333333
width = 0.066667
rect_height = 0.083333
cyl_radius = 0.022222
cyl_height = 0.666667

# Create the extruded rectangle
rect = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(rect_height)
)

# Position for the cylinder: place on one end along the length, centered along width, very close to the edge.
cyl_center_x = length / 2 - cyl_radius  # near the positive X edge
cyl_center_y = 0  # centered along Y
cyl_base_z = rect_height  # sits on top of the rectangle

# Create the cylinder on top of the rectangle
result = (
    rect
    .faces('>Z')
    .workplane()
    .transformed(offset=(cyl_center_x, cyl_center_y, 0))
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Export as STL
result.val().exportStl("CoT.stl")