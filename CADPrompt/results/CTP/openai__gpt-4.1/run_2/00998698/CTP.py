import cadquery as cq

# Parameters
oct_cut = 0.0625
rect_width = 0.5
rect_height = 0.433013
top_thick = 0.125
hex_diam = 0.5
hex_height = 0.75

# Octagon points
oct_pts = [
    (-rect_width/2 + oct_cut, -rect_height/2),
    (rect_width/2 - oct_cut, -rect_height/2),
    (rect_width/2, -rect_height/2 + oct_cut),
    (rect_width/2, rect_height/2 - oct_cut),
    (rect_width/2 - oct_cut, rect_height/2),
    (-rect_width/2 + oct_cut, rect_height/2),
    (-rect_width/2, rect_height/2 - oct_cut),
    (-rect_width/2, -rect_height/2 + oct_cut)
]

# Create top octagon
oct_top = (
    cq.Workplane('XY')
    .polyline(oct_pts + [oct_pts[0]])
    .close()
    .extrude(top_thick)
)

# Hexagon radius; diameter = 2 * radius * cos(pi/6) => radius = diameter / (2 * cos(pi/6))
# cos(pi/6) = 0.86602540378
hex_radius = hex_diam / (2 * 0.86602540378)

# Centers for hexes
y_offset = rect_height/2
hex_center1 = (0, y_offset, top_thick)
hex_center2 = (0, -y_offset, top_thick)

# Create hexagonal prisms protruding from top and bottom
good_hex_diam = hex_diam  # polygon() uses circumscribed diameter
hex1 = (
    cq.Workplane('XY')
    .center(hex_center1[0], hex_center1[1])
    .polygon(6, good_hex_diam)
    .extrude(hex_height)
)
hex2 = (
    cq.Workplane('XY')
    .center(hex_center2[0], hex_center2[1])
    .polygon(6, good_hex_diam)
    .extrude(-hex_height)
)

# Combine all parts
result = oct_top.union(hex1).union(hex2)

# Export as STL
result.val().exportStl('CTP.stl')