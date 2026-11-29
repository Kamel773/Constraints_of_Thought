import cadquery as cq

# Dimensions
rect_height = 0.2727275
rect_length = 0.477273
tri_base = 0.204545
prism_width = 0.75

# Calculate points for the pentagon
half_rect = rect_length / 2
half_tri = tri_base / 2

y0 = 0  # Bottom of rectangle
y1 = rect_height  # Top of rectangle (base of triangle)

# Rectangle bottom left
p1 = (-half_rect, y0)
# Rectangle bottom right
p2 = (half_rect, y0)
# Rectangle top right
p3 = (half_rect, y1)
# Triangle base right
p4 = (half_tri, y1)
# Triangle tip
p5 = (0, y1 + (tri_base / 2) / (3**0.5))  # Equilateral triangle height
# Triangle base left
p6 = (-half_tri, y1)
# Rectangle top left
p7 = (-half_rect, y1)

# The pentagon shape: bottom left -> bottom right -> top right -> triangle tip -> top left -> bottom left
# Actually, the shape has 6 points: bottom left, bottom right, rect top right, triangle tip, rect top left, back to bottom left
pts = [
    p1,  # bottom left
    p2,  # bottom right
    p3,  # rect top right
    p4,  # triangle base right
    p5,  # triangle tip
    p6,  # triangle base left
    p7   # rect top left
]

# Make the wire, then face, then extrude
pent_face = cq.Workplane("XY").polyline(pts).close().extrude(prism_width)

# Export to STL
pent_face.val().exportStl("ToT.stl")