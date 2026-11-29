import cadquery as cq

# Rectangle dimensions
length = 0.25
width = 0.75
height = 0.02

# Cylinder parameters
diam = 0.07
radius = diam / 2
cyl_height = 0.04

# Spacing between cylinder centers (place them side by side, just touching or a small gap)
cyl_spacing = diam * 1.1  # Slight gap between them

# Create the base rectangle
rect = cq.Workplane("XY").box(length, width, height)

# Calculate the position for the two cylinders
# Place them on one of the short sides (let's choose the -length/2 side)
# Center them along the width, side by side along width axis
y_offset = cyl_spacing / 2
x_pos = -length / 2 + radius  # Shift forward so base of cylinder is flush with rectangle edge
z_pos = height / 2  # On top of the rectangle

# Create the two cylinders
cyl1 = (
    cq.Workplane("XY")
    .workplane(offset=z_pos)
    .center(x_pos, y_offset)
    .circle(radius)
    .extrude(cyl_height)
)
cyl2 = (
    cq.Workplane("XY")
    .workplane(offset=z_pos)
    .center(x_pos, -y_offset)
    .circle(radius)
    .extrude(cyl_height)
)

# Combine all
result = rect.union(cyl1).union(cyl2)

# Export STL
result.val().exportStl("ToT.stl")