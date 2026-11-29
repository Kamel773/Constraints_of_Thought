import cadquery as cq
import math
outer_d = 1.5
ring_height = 0.010714
inner_d = outer_d - 0.342858
hole_d = 0.105429
hole_count = 3
hole_radius = outer_d/2 - (outer_d - inner_d)/4
result = (
    cq.Workplane("XY")
    .circle(outer_d/2)
    .circle(inner_d/2)
    .extrude(ring_height)
)
hole_points = []
for i in range(hole_count):
    angle = i * 360/hole_count
    x = hole_radius * math.cos(math.radians(angle))
    y = hole_radius * math.sin(math.radians(angle))
    hole_points.append((x, y))
result = result.faces("<Z").workplane(centerOption="CenterOfMass").pushPoints(hole_points).hole(hole_d)
result = result.rotate((0,0,0), (0,0,1), -90)
result.val().exportStl("MCTS_with_Const.stl")
