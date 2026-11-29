import cadquery as cq

length = 1.5
width = 0.017559
height = 0.546823
hole_diameter = 0.301003
hole_radius = hole_diameter / 2
hole_center_x0 = 0.446488
hole_center_y = width / 2
hole_center_z = height - 0.050167
hole_spacing = hole_diameter + 0.050167

plate = cq.Workplane('XY').box(length, width, height, centered=(False, False, False))
holes = [(hole_center_x0 + i * hole_spacing, hole_center_y, hole_center_z) for i in range(3)]

for hc in holes:
    # Move to the face '>Z', create workplane at (0,0,0), center at (hc[0], hc[1]), move up to correct Z, then cut the hole
    plate = (
        plate.faces('>Z')
             .workplane(origin=(0, 0, 0))
             .center(hc[0], hc[1])
             .transformed(offset=(0, 0, hc[2] - height))
             .hole(hole_diameter)
    )

# Center for rotation
cx = length / 2
cy = width / 2
cz = height / 2
result = plate.rotate((cx, cy, cz), (cx, cy, cz + 1), 180)

# Export as STL
result.val().exportStl('CTP.stl')