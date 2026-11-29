import cadquery as cq
import math

outer_radius = 0.18
epsilon = 0.0005
inner_radius = outer_radius - epsilon
sector_angle_deg = 30
sector_angle_rad = math.radians(sector_angle_deg)
path_width = 0.0075
path_length = 0.750037
path_center_x = -0.00375
path_center_y = 0
final_translate_x = 0.180047
final_translate_y = -0.375015
final_translate_z = 0
final_rotate_angle = 180

def sector_sketch(radius, angle_rad):
    # Create a sector with given radius and angle
    wp = cq.Workplane('XY')
    x = radius * math.sin(angle_rad/2)
    y = radius * math.cos(angle_rad/2)
    return (
        wp.moveTo(0, 0)
        .radiusArc((x, y), radius)
        .radiusArc((0, 0), radius)
        .close()
    )

# Create the path rectangle profile (the cross-section for sweep)
path_rect = cq.Workplane('XY').center(path_center_x, path_center_y).rect(path_width, path_width) # Square for cross-section

# Create the path to sweep along (straight along Z)
sweep_path = cq.Workplane('XY').moveTo(0, 0).lineTo(0, path_length)

# Create outer and inner solids by sweeping the sector profile along Z
outer_sector_wire = sector_sketch(outer_radius, sector_angle_rad)
inner_sector_wire = sector_sketch(inner_radius, sector_angle_rad)

# Sweep the sector outline along Z to make the 3D shell
outer_solid = outer_sector_wire.extrude(path_length, both=False)
inner_solid = inner_sector_wire.extrude(path_length, both=False)

# Subtract inner from outer to make a sector ring
sector_ring = outer_solid.cut(inner_solid)

# Translate and rotate as requested
result = sector_ring.translate((final_translate_x, final_translate_y, final_translate_z)).rotate((0, 0, 0), (0, 0, 1), final_rotate_angle)

# Export to STL
result.val().exportStl('CTP.stl')