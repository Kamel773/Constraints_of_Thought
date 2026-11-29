import cadquery as cq
import math
outer_diameter = 1.5
inner_diameter = outer_diameter - 0.342858
height = 0.010714
hole_diameter = 0.105429
d_ring = outer_diameter - inner_diameter
hole_radius = outer_diameter / 2 - d_ring / 4
angles = [0, 120, 240]
hole_points = [
    (hole_radius * math.cos(math.radians(a)), hole_radius * math.sin(math.radians(a))) for a in angles
]
ring = (
    cq.Workplane('XY')
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)
# Drill the holes as true through-holes from the top face all the way through
ring_with_holes = ring.faces('>Z').workplane().pushPoints(hole_points).hole(hole_diameter)
result = ring_with_holes.rotate((0, 0, 0), (0, 0, 1), -90)
result.val().exportStl("MCTS_with_Const.stl")
