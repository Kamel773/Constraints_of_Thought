import cadquery as cq
import math

outer_diameter = 1.5
height = 0.010714
inner_diameter = outer_diameter - 0.342858
hole_diameter = 0.105429
hole_count = 3
ring_thickness = (outer_diameter - inner_diameter) / 2
hole_radius = outer_diameter / 2 - ring_thickness / 2
rotation_angle = -90

# Create the ring
result = (
    cq.Workplane('XY')
    .circle(outer_diameter / 2)
    .extrude(height)
    .faces('>Z').workplane()
    .circle(inner_diameter / 2)
    .cutThruAll()
)

# Add holes
for i in range(hole_count):
    angle_deg = 120 * i  # 3 holes spaced 120 degrees apart
    x = math.cos(math.radians(angle_deg)) * hole_radius
    y = math.sin(math.radians(angle_deg)) * hole_radius
    result = result.faces('>Z').workplane().center(x, y).hole(hole_diameter, height)

# Rotate the part
result = result.rotate((0, 0, 0), (0, 0, 1), rotation_angle)

# Export as STL
result.val().exportStl('CTP.stl')