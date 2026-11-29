import cadquery as cq
import math

# Dimensions
d_outer = 1.5
ring_height = 0.010714
diff = 0.342858

d_inner = d_outer - diff
hole_diameter = 0.105429
ring_thickness = (d_outer - d_inner)/2

# Calculate radius for holes
hole_radius = (d_outer/2) - (ring_thickness/2)

# Create the base ring
ring = (
    cq.Workplane("XY")
    .circle(d_outer/2)
    .circle(d_inner/2)
    .extrude(ring_height)
)

# Add 3 holes in triangular formation
num_holes = 3
for i in range(num_holes):
    angle = 2*math.pi/num_holes * i
    x = hole_radius * math.cos(angle)
    y = hole_radius * math.sin(angle)
    ring = ring.faces(">Z").workplane(centerOption="CenterOfMass").pushPoints([(x, y)]).hole(hole_diameter)

# Rotate by -90 degrees about Z-axis
result = ring.rotate((0,0,0), (0,0,1), -90)

# Export to STL
result.val().exportStl("ToT.stl")