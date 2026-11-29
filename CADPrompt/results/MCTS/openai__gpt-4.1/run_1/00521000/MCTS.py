import cadquery as cq
import math

# Parameters
d_outer = 1.5
thickness = 0.171429 * 2  # 0.342858
height = 0.010714
d_inner = d_outer - thickness  # 1.157142
hole_diameter = 0.105429
# Compute placement radius for holes
# (outer diameter/2) - (outer diameter - inner diameter)/4
placement_radius = (d_outer / 2) - ((d_outer - d_inner) / 4)  # 0.7142855
# Angles for three holes in a triangular pattern
hole_angles = [0, 120, 240]

# 1. Sketch ring profile (two concentric circles)
ring = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height)
)

# 2. Cut three equally spaced holes in a triangular pattern
for angle_deg in hole_angles:
    angle_rad = math.radians(angle_deg)
    x = placement_radius * math.cos(angle_rad)
    y = placement_radius * math.sin(angle_rad)
    ring = ring.faces('>Z').workplane().center(x, y).hole(hole_diameter)

# 3. Rotate the final object -90 degrees around the Z-axis
final_obj = ring.rotate((0, 0, 0), (0, 0, 1), -90)

# 4. Export as STL
final_obj.val().exportStl("MCTS.stl")