import cadquery as cq
import math

outer_d = 1.5
inner_d = outer_d - 0.342858
ring_height = 0.010714
hole_d = 0.105429
hole_r = (outer_d / 2) - ((outer_d - inner_d) / 4)

# Step 1: Create the ring
result = (
    cq.Workplane('XY')
    .circle(outer_d / 2)
    .circle(inner_d / 2)
    .extrude(ring_height)
)

# Step 2: Create three holes in a triangular pattern
angle_step = 120
holes = []
for i in range(3):
    angle_deg = i * angle_step
    angle_rad = math.radians(angle_deg)
    x = hole_r * math.cos(angle_rad)
    y = hole_r * math.sin(angle_rad)
    holes.append((x, y))

# Step 3: Cut the holes
for pos in holes:
    result = result.faces('>Z').workplane().center(pos[0], pos[1]).hole(hole_d)

# Rotate the object by -90 degrees about the Z axis
result = result.rotate((0, 0, 0), (0, 0, 1), -90)

result.val().exportStl("MCTS_with_CoT.stl")