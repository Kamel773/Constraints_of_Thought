import cadquery as cq
import math

# Parameters
d_outer = 1.5
ring_thickness = 0.171429 * 2
height = 0.010714
d_inner = d_outer - ring_thickness
hole_diameter = 0.105429

# Calculate the radius at which to place the hole centers
hole_radius = (d_outer / 2) - (ring_thickness / 2)

# 1. Sketch two concentric circles (outer and inner)
ring = (
    cq.Workplane('XY')
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height)
)

# 2. Create three holes in a triangular formation
angles = [0, 120, 240]  # degrees
for angle in angles:
    theta = math.radians(angle)
    x = hole_radius * math.cos(theta)
    y = hole_radius * math.sin(theta)
    ring = (
        ring.faces('>Z')
        .workplane(centerOption='CenterOfMass')
        .center(x, y)
        .hole(hole_diameter)
    )

# 3. Rotate the final object by -90 degrees around the Z axis
ring = ring.rotate((0,0,0), (0,0,1), -90)

# Export to STL
ring.val().exportStl("MCTS.stl")