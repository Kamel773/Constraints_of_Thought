import cadquery as cq
import math

d_outer = 1.5
ring_thickness = 0.171429 * 2
height = 0.010714
d_inner = d_outer - ring_thickness
hole_diameter = 0.105429
hole_radius = (d_outer / 2) - ((d_outer - d_inner) / 4)

ring = (
    cq.Workplane('XY')
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height)
)

angles = [0, 120, 240]
hole_positions = []
for angle in angles:
    rad = math.radians(angle)
    x = hole_radius * math.cos(rad)
    y = hole_radius * math.sin(rad)
    hole_positions.append((x, y))

holes = ring.faces('>Z').workplane()
for x, y in hole_positions:
    holes = holes.pushPoints([(x, y)]).hole(hole_diameter)

final = holes.rotate((0, 0, 0), (0, 0, 1), -90)
final.val().exportStl("MCTS_with_CoT.stl")