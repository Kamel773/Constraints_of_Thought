import cadquery as cq

w = 1.30586
h_rect = 0.616516
h_total = 1.25576
tri_cut_base = 0.019678
tri_cut_height = 0.101205
plate_thickness = 0.023051
center_x = 0.605354
center_y = -0.75
center_z = 0

half_w = w / 2
half_h_rect = h_rect / 2

apex_y = half_h_rect + (h_total - h_rect)

poly_pts = [
    (-half_w, -half_h_rect),
    (half_w, -half_h_rect),
    (half_w, half_h_rect),
    (0, apex_y),
    (-half_w, half_h_rect)
]

cut1 = [
    (-half_w, -half_h_rect),
    (-half_w + tri_cut_base, -half_h_rect),
    (-half_w, -half_h_rect + tri_cut_height)
]

cut2 = [
    (half_w, -half_h_rect),
    (half_w - tri_cut_base, -half_h_rect),
    (half_w, -half_h_rect + tri_cut_height)
]

# Build the base polygon
s = cq.Workplane('XY').polyline(poly_pts).close().extrude(plate_thickness)

# Cut the two triangles from the base solid
s = s.faces('>Z').workplane().polyline(cut1).close().cutThruAll()
s = s.faces('>Z').workplane().polyline(cut2).close().cutThruAll()

# Rotate and translate as requested
s = s.rotate((0, 0, 0), (0, 0, 1), -90)
s = s.translate((center_x, center_y, center_z))

# Export to STL
s.val().exportStl('CoV.stl')