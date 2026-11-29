import cadquery as cq
import math

outer_radius = 0.18
epsilon = 0.001
inner_radius = outer_radius - epsilon
sector_angle = math.pi / 6
rect_width = 0.0075
rect_length = 0.750037
rect_center_x = -0.00375
rect_center_y = 0
translation_x = 0.180047
translation_y = -0.375015
translation_z = 0
rotation_angle_z = 180

def sector_wire(radius, angle):
    # Create sector wire as a closed shape (arc plus two lines)
    wp = cq.Workplane('XZ')
    wp = wp.moveTo(0, 0)
    # Go to first point on circle (0 degrees)
    wp = wp.lineTo(radius * math.sin(0), radius * math.cos(0))
    # Arc to sector_angle
    wp = wp.radiusArc((radius * math.sin(angle), radius * math.cos(angle)), radius)
    # Line back to center
    wp = wp.lineTo(0, 0)
    # Do NOT call .close() here; Workplane wires are closed if the endpoints match
    # Return face from the wire
    sector_face = wp.close().consolidateWires().face()
    return sector_face

# Create faces for sectors
outer_sector = sector_wire(outer_radius, sector_angle)
inner_sector = sector_wire(inner_radius, sector_angle)

# Create the rectangle profile for sweeping (as a face)
rect_profile = (
    cq.Workplane('XY')
    .center(rect_center_x, rect_center_y)
    .rect(rect_width, rect_length)
    .close()
)

# Sweep the rectangle along the *perimeter* (outer_sector and inner_sector are faces)
swept_outer = outer_sector.sweep(rect_profile, isFrenet=True)
swept_inner = inner_sector.sweep(rect_profile, isFrenet=True)

# Subtract inner from outer, then transform
result = (
    swept_outer
    .cut(swept_inner)
    .translate((translation_x, translation_y, translation_z))
    .rotate((0, 0, 0), (0, 0, 1), rotation_angle_z)
)

# Export to STL
result.val().exportStl("CTP.stl")