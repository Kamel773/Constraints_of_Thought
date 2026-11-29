import cadquery as cq
import math

# Triangle side length
side = 0.929516
# Semicircle diameter
semi_diam = 2/3 * side  # ~0.619677
# Triangle height
tri_height = math.sqrt(side**2 - (side/2)**2)

# Triangle vertices (pointing down)
p1 = (0, 0)
p2 = (side, 0)
p3 = (side/2, -tri_height)

# Bottom corner (where semicircle will be cut): p3
semi_center = p3
semi_radius = semi_diam / 2

# Angle for semicircle: from left to right, opening upwards
# Find points where semicircle meets triangle bottom edges
def point_on_circle(center, radius, angle_deg):
    angle_rad = math.radians(angle_deg)
    return (center[0] + radius * math.cos(angle_rad), center[1] + radius * math.sin(angle_rad))

# The two points are offset by 90 degrees left and right from vertical (downward)
pt_left = point_on_circle(semi_center, semi_radius, 150)  # 150 degrees from horizontal
pt_right = point_on_circle(semi_center, semi_radius, 30)  # 30 degrees from horizontal

# Start sketch
result = (
    cq.Workplane("XY")
    # Draw triangle minus semicircle
    .moveTo(*p1)
    .lineTo(*p2)
    .lineTo(*pt_right)
    .threePointArc(semi_center, pt_left)
    .lineTo(*p1)
    .close()
    .extrude(0.3)
)

# Export
result.val().exportStl("ToT.stl")