import cadquery as cq

rect_width = 0.5
rect_height = 0.433013
oct_cut_size = min(rect_width, rect_height) / 4
surface_thickness = 0.125
hex_diameter = 0.5
hex_radius = hex_diameter / 2
hex_height = 0.75

# Instead, construct octagon points
# Starting from upper right and going CCW

oct_pts = [
    (rect_width/2 - oct_cut_size, rect_height/2),
    (rect_width/2, rect_height/2 - oct_cut_size),
    (rect_width/2, -rect_height/2 + oct_cut_size),
    (rect_width/2 - oct_cut_size, -rect_height/2),
    (-rect_width/2 + oct_cut_size, -rect_height/2),
    (-rect_width/2, -rect_height/2 + oct_cut_size),
    (-rect_width/2, rect_height/2 - oct_cut_size),
    (-rect_width/2 + oct_cut_size, rect_height/2)
]

# Octagonal plate
result = cq.Workplane('XY').polyline(oct_pts).close().extrude(surface_thickness)

# Hex at +Y (on top)
hex1 = (
    cq.Workplane('XY')
    .center(0, rect_height/2)
    .polygon(6, hex_diameter)
    .extrude(hex_height)
)

# Hex at -Y (on bottom)
hex2 = (
    cq.Workplane('XY')
    .center(0, -rect_height/2)
    .polygon(6, hex_diameter)
    .extrude(hex_height)
)

result = result.union(hex1).union(hex2)

result.val().exportStl("CTP.stl")