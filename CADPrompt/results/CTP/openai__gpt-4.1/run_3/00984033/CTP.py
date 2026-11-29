import cadquery as cq

# Define parameters
l = 1.5
w = 0.017559
h = 0.546823
d = 0.301003
r = d / 2
first_hole_offset_x = 0.446488
first_hole_offset_y = 0.050167
hole_spacing = d + 0.050167

# Create the base box
result = cq.Workplane('XY').box(l, w, h, combine=True)

# Hole positions
holes = [(first_hole_offset_x + i * hole_spacing, w / 2, h - first_hole_offset_y) for i in range(3)]

# Add holes
for (x, y, z) in holes:
    result = result.faces('>Z').workplane(centerOption='CenterOfMass').transformed(offset=(x - (l / 2), y - (w / 2), 0)).hole(d)

# Rotate the part
result = result.rotate((0, 0, 0), (0, 0, 1), 180)

# Export to STL
result.val().exportStl('CTP.stl')