import cadquery as cq

# Dimensions
total_width = 0.477273      # Width of the rectangle (base of pentagon)
rect_height = 0.2727275    # Height of the rectangle (lower part)
tri_base = 0.204545        # Base of the top triangle
prism_width = 0.75         # Extrusion width

# Calculate x positions for rectangle base and triangle base
rect_half = total_width / 2
tri_half = tri_base / 2

# Vertices of the pentagon (starting from bottom left, CCW)
p1 = (-rect_half, 0)
p2 = (rect_half, 0)
p3 = (rect_half, rect_height)
p4 = (tri_half, rect_height)
p5 = (0, rect_height + (tri_base/2))  # Apex above the center of the triangle base
p6 = (-tri_half, rect_height)

# Sequence: bottom-left, bottom-right, top-right-rect, right-tri-base, apex, left-tri-base
pent_points = [p1, p2, p3, p4, p5, p6]

# Create the pentagonal face
result = (
    cq.Workplane("XY")
    .polyline(pent_points)
    .close()
    .extrude(prism_width)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")