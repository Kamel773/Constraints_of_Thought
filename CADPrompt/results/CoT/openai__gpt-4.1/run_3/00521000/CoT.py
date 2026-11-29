import cadquery as cq
import math

# Parameters
d_outer = 1.5
ring_height = 0.010714
diff = 0.342858  # 0.171429*2
d_inner = d_outer - diff
hole_dia = 0.105429

# Calculate radius for hole placement
r_holes = (d_outer / 2) - ((d_outer - d_inner) / 4)
num_holes = 3
angle_step = 360 / num_holes

# Create the ring
ring = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(ring_height)
)

# Create holes in a triangular (equilateral) formation
for i in range(num_holes):
    angle = math.radians(i * angle_step)
    x = r_holes * math.cos(angle)
    y = r_holes * math.sin(angle)
    ring = ring.faces("<Z").workplane(centerOption="CenterOfMass").pushPoints([(x, y)]).hole(hole_dia)

# Rotate the object -90 degrees around the Z-axis
ring = ring.rotate((0, 0, 0), (0, 0, 1), -90)

# Export to STL
ring.val().exportStl("CoT.stl")