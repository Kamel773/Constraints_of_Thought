import cadquery as cq
import math

outer_diameter = 1.5
inner_diameter = outer_diameter - 0.342858
height = 0.010714
hole_diameter = 0.105429
hole_radius = (outer_diameter / 2) - ((outer_diameter - inner_diameter) / 4)

ring_profile = cq.Workplane("XY").circle(outer_diameter / 2).circle(inner_diameter / 2)
ring = ring_profile.extrude(height)
hole_centers = []
for i in range(3):
    angle = math.radians(i * 120)
    x = hole_radius * math.cos(angle)
    y = hole_radius * math.sin(angle)
    hole_centers.append((x, y))
for (x, y) in hole_centers:
    ring = ring.faces("<Z").workplane(centerOption="CenterOfMass").pushPoints([(x, y)]).hole(hole_diameter)
result = ring.rotate((0, 0, 0), (0, 0, 1), -90)
result.val().exportStl("MCTS_with_Const.stl")
