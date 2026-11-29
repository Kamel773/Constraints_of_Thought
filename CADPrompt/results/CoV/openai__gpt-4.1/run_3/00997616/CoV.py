import cadquery as cq

w = 1.30586
h_rect = 0.616516
total_h = 1.25576
tri_h = total_h - h_rect
tri_cut_base = 0.019678
tri_cut_height = 0.101205
plate_thick = 0.023051

# Define pentagon profile with corner cutouts
pts = [
    (-w/2 + tri_cut_base, -h_rect/2),
    (w/2 - tri_cut_base, -h_rect/2),
    (w/2, -h_rect/2 + tri_cut_height),
    (w/2, h_rect/2),
    (0, h_rect/2 + tri_h),
    (-w/2, h_rect/2),
    (-w/2, -h_rect/2 + tri_cut_height)
]

result = cq.Workplane('XY').polyline(pts).close().extrude(plate_thick)
result = result.rotate((0, 0, 0), (0, 0, 1), -90).translate((0.605354, -0.75, 0))

# Save the STL
result.val().exportStl("CoV.stl")