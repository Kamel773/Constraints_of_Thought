import cadquery as cq

# Parameters
d1 = 1.5         # Diameter of base cylinder
h1 = 0.06        # Height of base cylinder
d2 = 0.75        # Diameter of second cylinder
h2 = 0.375       # Height of second cylinder
rect_len = 0.21  # Rectangle length (along X)
rect_wid = 0.45  # Rectangle width (along Y)
pad = 0.12       # Padding from outer edge

# Create base cylinder
result = cq.Workplane("XY").circle(d1/2).extrude(h1)

# Create second cylinder on top, centered
result = result.union(
    cq.Workplane("XY").circle(d2/2).extrude(h2)
)

# Calculate rectangle position (on right side of second cylinder)
# Rectangle is to be cut from the base cylinder, so it's located at Z=0
# X position: from center to edge is d1/2, minus padding, minus half rect length (so it's inside the edge)
rect_x = (d1 / 2) - pad - (rect_len / 2)
rect_y = 0  # Centered in Y
rect_z = 0  # At base

# Cut rectangle
rect_cut = (
    cq.Workplane("XY")
    .center(rect_x, rect_y)
    .rect(rect_len, rect_wid)
    .extrude(h1 + 0.01)  # Slightly taller to ensure through cut
)

result = result.cut(rect_cut)

# Export to STL
result.val().exportStl("ToT.stl")