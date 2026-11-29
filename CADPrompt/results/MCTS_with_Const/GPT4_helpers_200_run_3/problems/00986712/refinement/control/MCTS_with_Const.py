import cadquery as cq

rect_length = 0.875
rect_width = 0.15
extrude_height = 1.5
fillet_radius = 0.25
hole_diameter = 0.3
hole_radius = hole_diameter / 2.0
pad = -0.639071

# 1. Create a rectangle sketch
sk = cq.Sketch().rect(rect_length, rect_width)

# 2. Fillet only the two corners on the upper Y edge, and only if radius fits
if fillet_radius < min(rect_length, rect_width) / 2.0:
    sk = sk.vertices(lambda v: abs(v.y - rect_width / 2) < 1e-6).fillet(fillet_radius)

# 3. Extrude
solid = cq.Workplane("XY").placeSketch(sk).extrude(extrude_height)

# 4. Place two holes on the upper face
x1 = -rect_length / 2 + abs(pad)
x2 = rect_length / 2 - abs(pad)
y = rect_width / 2
z = extrude_height - abs(pad)
# Since holes are to be made on the large flat face, use Y for offset
hole_pts = [(x1, y), (x2, y)]

result = solid.faces('>Y').workplane(centerOption="CenterOfMass").pushPoints(hole_pts).hole(hole_diameter)

result.val().exportStl("MCTS_with_Const.stl")