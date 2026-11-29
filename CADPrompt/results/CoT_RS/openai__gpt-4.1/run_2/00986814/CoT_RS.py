import cadquery as cq

# Rectangle dimensions
length = 0.25  # along X
width = 0.75   # along Y
height = 0.02  # along Z

# Cylinder parameters
cyl_dia = 0.07
cyl_rad = cyl_dia / 2
cyl_height = 0.04

# Cylinder positions (on one end, next to each other along Y)
# Place both near the leftmost X face, centered in Y, spaced apart so they don't overlap but are next to each other
# Let's place them such that their centers are offset from the -X edge by cyl_rad, and along Y symmetric about center
y_spacing = cyl_dia * 1.1  # a little extra so they don't touch
center1 = (-length/2 + cyl_rad, -y_spacing/2)
center2 = (-length/2 + cyl_rad, +y_spacing/2)

# Start with rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Add two cylinders on top of the rectangle, at one end
result = (
    result
    .faces("<Z")  # top face
    .workplane()
    .pushPoints([center1, center2])
    .circle(cyl_rad)
    .extrude(cyl_height)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")