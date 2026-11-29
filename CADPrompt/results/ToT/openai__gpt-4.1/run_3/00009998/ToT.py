import cadquery as cq

# Rectangle dimensions
length = 0.333333
width = 0.066667
rect_height = 0.083333

# Cylinder dimensions
cyl_radius = 0.022222
cyl_height = 0.666667

# Create base rectangle (extruded box)
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(rect_height)
)

# Calculate cylinder position: place it near one short edge, centered along width
# Place the cylinder so its base is flush with the rectangle's top surface
# X: One long edge: -(length/2) + cyl_radius (so it's very close to edge but not over)
# Y: centered: 0
cyl_x = -(length/2) + cyl_radius + 1e-5  # add a small epsilon to avoid overhang
cyl_y = 0
cyl_z = rect_height  # on top of rectangle

cylinder = (
    cq.Workplane("XY")
    .workplane(offset=cyl_z)
    .center(cyl_x, cyl_y)
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Combine the base and the cylinder
result = base.union(cylinder)

# Export to STL
result.val().exportStl("ToT.stl")