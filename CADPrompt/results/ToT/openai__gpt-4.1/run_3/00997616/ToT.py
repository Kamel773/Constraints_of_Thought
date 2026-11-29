import cadquery as cq

# Parameters
total_width = 1.30586
rect_height = 0.616516
total_height = 1.25576
extrude_height = 0.023051
corner_tri_base = 0.019678
corner_tri_height = 0.101205

# Start at (0, 0) for bottom-left corner of the rectangle
# Draw rectangle
pts = [
    (0, 0),  # bottom left
    (total_width, 0),  # bottom right
    (total_width, rect_height),  # top right
    (0, rect_height)  # top left
]

# Triangle apex (isosceles triangle on top)
triangle_apex_y = total_height
triangle_apex_x = total_width / 2

# Build basic rectangle + top triangle shape
poly_pts = [
    pts[0],
    pts[1],
    pts[2],
    (triangle_apex_x, triangle_apex_y),
    pts[3],
    pts[0]
]

# Remove bottom-left corner triangle
# Bottom-left triangle: base along x, height up y
bl_tri_pts = [
    (0, 0),
    (corner_tri_base, 0),
    (0, corner_tri_height)
]

# Remove bottom-right corner triangle
# Bottom-right triangle: base along x, height up y
br_tri_pts = [
    (total_width, 0),
    (total_width - corner_tri_base, 0),
    (total_width, corner_tri_height)
]

result = (
    cq.Workplane("XY")
    .polyline(poly_pts).close()
    .extrude(extrude_height)
)

# Cut out the corner triangles
result = (
    result
    .faces("<Z").workplane()
    .polyline(bl_tri_pts).close().cutBlind(extrude_height)
    .faces("<Z").workplane()
    .polyline(br_tri_pts).close().cutBlind(extrude_height)
)

# Rotate -90 deg around Z, then translate to center at (0.605354, -0.75, 0)
result = (
    result
    .rotate((0,0,0), (0,0,1), -90)
    .translate((0.605354, -0.75, 0))
)

# Export to STL
result.val().exportStl("ToT.stl")