import cadquery as cq
import math

# Parameters
d_outer = 1.5
height = 0.010714
delta = 0.342858  # 0.171429*2
d_inner = d_outer - delta
hole_d = 0.105429
ring_thickness = (d_outer - d_inner) / 2

# Calculate radius for hole centers
hole_r = (d_outer / 2) - (ring_thickness / 2)

# Create ring
ring = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height)
)

# Positions for 3 holes in a triangle
hole_positions = []
for i in range(3):
    angle_rad = math.radians(i * 120)  # 0, 120, 240 degrees
    x = hole_r * math.cos(angle_rad)
    y = hole_r * math.sin(angle_rad)
    hole_positions.append((x, y))

# Cut holes
for pos in hole_positions:
    ring = (
        ring.faces('>Z').workplane(centerOption='CenterOfMass')
        .pushPoints([pos])
        .hole(hole_d)
    )

# Rotate the final object by -90 degrees around Z axis
ring = ring.rotate((0,0,0), (0,0,1), -90)

# Export
ring.val().exportStl("CoT.stl")
