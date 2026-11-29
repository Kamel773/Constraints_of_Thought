import cadquery as cq
import math

# Parameters
d_outer = 1.5
h_ring = 0.010714
d_inner = d_outer - 0.342858  # 1.157142
hole_d = 0.105429
hole_count = 3
# Calculate placement radius for holes
hole_rad = (d_outer/2) - ((d_outer - d_inner)/4)  # 0.8785715

# Step 1: Create ring profile
ring = (
    cq.Workplane("XY")
    .circle(d_outer/2)
    .circle(d_inner/2)
    .extrude(h_ring)
)

# Step 2 & 3: Create and cut holes in triangular pattern
angles = [0, 120, 240]
for angle in angles:
    theta = math.radians(angle)
    x = hole_rad * math.cos(theta)
    y = hole_rad * math.sin(theta)
    ring = ring.faces("<Z").workplane(centerOption="CenterOfMass").pushPoints([(x, y)]).hole(hole_d)

# Final rotation by -90 degrees about Z axis
ring = ring.rotate((0, 0, 0), (0, 0, 1), -90)

ring.val().exportStl("MCTS_with_CoT.stl")