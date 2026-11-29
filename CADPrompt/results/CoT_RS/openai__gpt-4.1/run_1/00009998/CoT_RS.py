import cadquery as cq

# Parameters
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

# Calculate position for the cylinder: place it near one short edge, centered along the width
# Place the cylinder so its base sits on top of the rectangle
cyl_x = rect_length/2 - cyl_radius  # Very close to the positive X edge
cyl_y = 0  # Centered along Y
cyl_z = rect_height  # On top of the rectangle

# Create the cylinder
cylinder = (
    cq.Workplane("XY")
    .workplane(offset=cyl_z)
    .center(cyl_x, cyl_y)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Combine both shapes
result = rect.union(cylinder)

# Export to STL
result.val().exportStl("CoT_RS.stl")