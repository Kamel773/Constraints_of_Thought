import cadquery as cq

s = 0.5
h = 0.433013
tri_x = 0.0625
tri_y = 0.0625

# Create the base solid by extruding the rectangle first
base = cq.Workplane('XY').rect(s, h).extrude(0.125)

# Cut small rectangles out of the four corners
cutouts = (
    cq.Workplane('XY')
    .pushPoints([(-s/2, -h/2), (s/2, -h/2), (s/2, h/2), (-s/2, h/2)])
    .rect(tri_x, tri_y)
    .extrude(0.125)
)

base = base.cut(cutouts)

hex_diam = 0.5
hex_height = 0.75

# Add first hex prism on '-s/2' in X
hex1 = base.faces('>Z').workplane(origin=(-s/2, 0)).polygon(6, hex_diam).extrude(hex_height)
# Add second hex prism on '+s/2' in X
hex2 = hex1.faces('>Z').workplane(origin=(s, 0)).polygon(6, hex_diam).extrude(hex_height)

result = hex2
result.val().exportStl('CoV.stl')