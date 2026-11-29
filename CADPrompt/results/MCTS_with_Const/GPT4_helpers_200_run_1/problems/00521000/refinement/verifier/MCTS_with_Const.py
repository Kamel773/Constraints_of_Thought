import cadquery as cq
import math

# Parameters
outer_diameter = 1.5
inner_diameter = outer_diameter - 0.342858  # 1.157142
height = 0.010714
hole_diameter = 0.105429
ring_thickness = (outer_diameter - inner_diameter) / 2
hole_radius = (outer_diameter / 2) - ((outer_diameter - inner_diameter) / 4)

# Create ring profile (2D)
ring_profile = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
)

# Extrude to ring height
ring = ring_profile.extrude(height)

# Positions for holes (triangular pattern)
hole_centers = []
for i in range(3):
    angle = math.radians(i * 120)
    x = hole_radius * math.cos(angle)
    y = hole_radius * math.sin(angle)
    hole_centers.append((x, y))

# Cut the three holes through the ring using cutThruAll to ensure through holes
for (x, y) in hole_centers:
    ring = ring.faces("<Z").workplane(centerOption="CenterOfMass").pushPoints([(x, y)]).hole(hole_diameter, depth=None)

# Rotate the ring by -90 degrees about Z axis
result = ring.rotate((0, 0, 0), (0, 0, 1), -90)

result.val().exportStl("MCTS_with_Const.stl")
