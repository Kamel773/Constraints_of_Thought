import cadquery as cq

length = 0.051687
width = 0.120604
trapezium_base = length
trapezium_top = 0.025
trapezium_height = 0.03
extrusion_height = 0.75

r_minx = -length / 2
r_maxx = length / 2
r_miny = -width / 2
r_maxy = width / 2

t_basey = r_maxy
# Ensure the trapezium_top is not too narrow to create valid geometry
# t_topx1 and t_topx2 must be within [r_minx, r_maxx]
t_topy = r_maxy + trapezium_height
t_basex1 = r_minx
t_basex2 = r_maxx
t_topx1 = -trapezium_top / 2
# Clamp top vertices so they're not outside of base range
t_topx1 = max(t_topx1, r_minx)
t_topx2 = trapezium_top / 2
t_topx2 = min(t_topx2, r_maxx)

# The polyline must not have coincident points or edges of zero length.
# Remove duplicate or reversed points if necessary.
poly_points = [
    (r_minx, r_miny),  # bottom left rectangle
    (r_maxx, r_miny),  # bottom right rectangle
    (r_maxx, r_maxy),  # top right rectangle
    (t_basex2, t_basey),  # right bottom point of trapezium base (same as r_maxx, r_maxy)
    (t_topx2, t_topy),   # right point of trapezium top
    (t_topx1, t_topy),   # left point of trapezium top
    (t_basex1, t_basey),  # left bottom point of trapezium base (same as r_minx, r_maxy)
    # (r_minx, r_maxy)    # already covered by t_basex1, t_basey
]

# Remove adjacent duplicate points
unique_poly_points = [poly_points[0]]
for pt in poly_points[1:]:
    if pt != unique_poly_points[-1]:
        unique_poly_points.append(pt)

result = (
    cq.Workplane('XY')
    .polyline(unique_poly_points)
    .close()
    .extrude(extrusion_height)
)
result.val().exportStl('CoV.stl')