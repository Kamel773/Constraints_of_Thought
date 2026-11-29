import cadquery as cq
import math

h = 0.010714
# Outer diameter
d_outer = 1.5
# Inner diameter
d_inner = d_outer - 0.342858
# Hole diameter
d_hole = 0.105429
# Radius at which holes are placed
r_hole = d_outer / 2 - ((d_outer - d_inner) / 4)

# Create base ring
result = (
    cq.Workplane('XY')
    .circle(d_outer/2)
    .extrude(h)
    .faces('>Z')
    .workplane()
    .circle(d_inner/2)
    .cutThruAll()
)

# Angles for three holes
angles = [0, 120, 240]
hole_positions = []
for a in angles:
    x = r_hole * math.cos(math.radians(a))
    y = r_hole * math.sin(math.radians(a))
    hole_positions.append((x, y))

# Drill holes
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .pushPoints(hole_positions)
    .hole(d_hole, h)
)

# Rotate the part
result = result.rotate((0, 0, 0), (0, 0, 1), -90)

# Export to STL
result.val().exportStl('CTP.stl')