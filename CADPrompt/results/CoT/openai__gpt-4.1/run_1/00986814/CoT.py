import cadquery as cq

# Rectangle dimensions
length = 0.25  # X direction
width = 0.75   # Y direction
height = 0.02  # Z direction

# Cylinder dimensions
cyl_dia = 0.07
cyl_rad = cyl_dia / 2
cyl_height = 0.04

# Position cylinders near one end, next to each other along the width
gap = 0.01  # Small gap between cylinders and edge

# Calculate Y positions for the two cylinders
# Centered about the width, spaced so they are next to each other
y1 = -(width/2) + cyl_rad + gap
# Place the second cylinder next to the first along Y
y2 = y1 + cyl_dia + gap

# X position: on one end of the rectangle
x_cyl = -(length/2) + cyl_rad + gap

# 1. Create the base rectangle
base = cq.Workplane("XY").rect(length, width).extrude(height)

# 2. On top face, draw and extrude two circles (cylinders)
cylinders = (
    base.faces("+Z")
    .workplane(
        centerOption="CenterOfMass"
    )
    .pushPoints([(x_cyl, y1), (x_cyl, y2)])
    .circle(cyl_rad)
    .extrude(cyl_height)
)

# Export to STL
cylinders.val().exportStl("CoT.stl")