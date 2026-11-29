import cadquery as cq

# Trapezium dimensions
base_len = 0.3         # bottom length
top_len = 0.225        # top length
trapezoid_height = 0.1875
extrude_len = 0.75

# Calculate half-widths for centering
half_base = base_len / 2
half_top = top_len / 2
half_height = trapezoid_height / 2

# Vertices of isosceles trapezium (centered at (0,0))
# Bottom edge: y = -h/2, from -half_base to +half_base
# Top edge: y = +h/2, from -half_top to +half_top
pts = [
    (-half_base, -half_height),
    (half_base, -half_height),
    (half_top, half_height),
    (-half_top, half_height)
]

# Create the sketch and extrude
result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(extrude_len)
)

# Export as STL
result.val().exportStl("ToT.stl")