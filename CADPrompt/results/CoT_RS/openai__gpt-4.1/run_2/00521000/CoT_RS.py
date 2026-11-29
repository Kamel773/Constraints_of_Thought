import cadquery as cq
import math

# Parameters
d_outer = 1.5
height = 0.010714
diff = 0.342858

d_inner = d_outer - diff
hole_dia = 0.105429
# Calculate radial position of hole centers
ring_thickness = (d_outer - d_inner) / 2
hole_radius = (d_outer / 2) - (ring_thickness / 2)

# Create ring (as a hollow cylinder)
ring = (
    cq.Workplane('XY')
    .circle(d_outer/2)
    .circle(d_inner/2)
    .extrude(height)
)

# Add 3 holes in an equilateral triangle arrangement
for i in range(3):
    angle_deg = i * 120
    angle_rad = math.radians(angle_deg)
    x = hole_radius * math.cos(angle_rad)
    y = hole_radius * math.sin(angle_rad)
    ring = ring.faces('>Z').workplane(centerOption='CenterOfBoundBox').pushPoints([(x, y)]).hole(hole_dia)

# Rotate the ring by -90 deg around Z axis
ring = ring.rotate((0,0,0), (0,0,1), -90)

# Export to STL
ring.val().exportStl("CoT_RS.stl")