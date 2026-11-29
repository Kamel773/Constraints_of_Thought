import cadquery as cq
import math

# Dimensions
d_outer = 1.5
height = 0.010714
diff = 0.342858  # 0.171429*2
d_inner = d_outer - diff
hole_dia = 0.105429

# Calculate position radius for holes
ring_width = (d_outer - d_inner)
hole_radius = (d_outer / 2) - (ring_width / 2)

# Create ring (as a hollow cylinder)
ring = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height)
)

# Create three holes in a triangular formation
def place_holes(obj):
    for i in range(3):
        angle_deg = i * 120
        angle_rad = math.radians(angle_deg)
        x = hole_radius * math.cos(angle_rad)
        y = hole_radius * math.sin(angle_rad)
        obj = obj.faces("<Z").workplane(centerOption='CenterOfMass').pushPoints([(x, y)]).hole(hole_dia)
    return obj

ring_with_holes = place_holes(ring)

# Rotate the final object by -90 degrees around Z
final = ring_with_holes.rotate((0, 0, 0), (0, 0, 1), -90)

# Export STL
final.val().exportStl("CoT.stl")
