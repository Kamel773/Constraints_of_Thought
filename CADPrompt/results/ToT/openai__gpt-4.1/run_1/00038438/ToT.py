import cadquery as cq

# Rhombus dimensions
length = 0.375   # Major diagonal
width = 0.11438 # Minor diagonal
height = 0.75   # Extrude height

# Calculate the four vertices of the rhombus centered at (0, 0)
# The diagonals are perpendicular and bisect each other
v1 = ( length/2,     0)
v2 = (    0,   width/2)
v3 = (-length/2,     0)
v4 = (    0,  -width/2)

# Create the rhombus as a closed polyline
result = (
    cq.Workplane("XY")
    .polyline([v1, v2, v3, v4, v1])
    .close()
    .extrude(height)
)

result.val().exportStl("ToT.stl")