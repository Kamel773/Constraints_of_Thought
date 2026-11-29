import cadquery as cq
import math

# Parameters
d_outer = 1.5
ring_height = 0.010714
diff = 0.342858  # 0.171429*2
d_inner = d_outer - diff
hole_dia = 0.105429
# Calculate the radius where the holes should be placed
ring_thickness = (d_outer - d_inner)
hole_radius = (d_outer/2) - (ring_thickness/4)

# Create ring
ring = (
    cq.Workplane("XY")
    .circle(d_outer/2)
    .circle(d_inner/2)
    .extrude(ring_height)
)

# Positions for the 3 holes in a triangle
hole_angles = [0, 120, 240]  # degrees
hole_positions = [
    (
        hole_radius * math.cos(math.radians(a)),
        hole_radius * math.sin(math.radians(a))
    )
    for a in hole_angles
]

# Add holes
for pos in hole_positions:
    ring = ring.faces('>Z').workplane().pushPoints([pos]).hole(hole_dia)

# Rotate the object -90 deg about Z
ring = ring.rotate((0,0,0), (0,0,1), -90)

# Export as STL
ring.val().exportStl("ToT.stl")