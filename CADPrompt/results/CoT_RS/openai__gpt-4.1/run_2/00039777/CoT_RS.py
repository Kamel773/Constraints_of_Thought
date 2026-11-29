import cadquery as cq

# Dimensions
height = 0.103604
length = 0.725228
# Calculate offsets for vertices
x0, y0 = 0, 0
x1, y1 = length, 0
# Top split points
split_offset = length/4 + 0.0155
x2, y2 = 0.932436, split_offset
x3, y3 = 1.05676, length/2
x4, y4 = 0.932436, length - split_offset
x5, y5 = length, length
x6, y6 = 0, length

# List of vertices in order
overts = [
    (x0, y0),
    (x1, y1),
    (x2, y2),
    (x3, y3),
    (x4, y4),
    (x5, y5),
    (x6, y6)
]

# Make the pentagon-like face
result = (
    cq.Workplane("XY")
    .polyline(overts)
    .close()
    .extrude(height)
    # Optional: align the object such that the base sits on Z=0 and is oriented as needed
    .translate((0,0,-height/2)) # Centered in Z
    .rotate((0,0,0), (0,0,1), 0) # No rotation, modify if needed
)

# Export as STL
result.val().exportStl("CoT_RS.stl")