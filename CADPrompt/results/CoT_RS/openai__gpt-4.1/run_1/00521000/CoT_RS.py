import cadquery as cq
import math

# Parameters
d_outer = 1.5
height = 0.010714
diff = 0.342858  # 0.171429*2
d_inner = d_outer - diff
hole_d = 0.105429

# Compute radius for hole centers
ring_thickness = (d_outer - d_inner) / 2
hole_r = (d_outer / 2) - ring_thickness / 2

# Angles for triangular formation (120 degrees apart)
angles_deg = [0, 120, 240]
angles_rad = [math.radians(a) for a in angles_deg]

# Create the ring
result = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height)
)

# Add holes
for a in angles_rad:
    x = hole_r * math.cos(a)
    y = hole_r * math.sin(a)
    result = (
        result.faces(">Z")
        .workplane(centerOption="CenterOfMass")
        .pushPoints([(x, y)])
        .hole(hole_d)
    )

# Rotate the final object by -90 degrees around the Z-axis
result = result.rotate((0,0,0), (0,0,1), -90)

# Export STL
result.val().exportStl("CoT_RS.stl")
