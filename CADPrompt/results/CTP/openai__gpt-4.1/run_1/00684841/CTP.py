import cadquery as cq
import math

r_outer = 0.18
epsilon = 0.001
r_inner = r_outer - epsilon
sector_angle_deg = 30
sector_angle_rad = math.radians(sector_angle_deg)
rect_w = 0.0075
rect_h = 0.750037
rect_cx = -0.00375
rect_cy = 0
translate_x = 0.180047
translate_y = -0.375015
translate_z = 0
rotation_angle_deg = 180

def sector_wire(radius, angle_rad):
    # Create a sector as a closed Wire (needs two radiusArc and closing line)
    wp = cq.Workplane('XZ')
    # Start at center
    wp = wp.moveTo(0, 0)
    # Move to edge at (0, radius)
    wp = wp.lineTo(0, radius)
    # Arc to the other edge
    x = radius * math.sin(angle_rad)
    y = radius * math.cos(angle_rad)
    wp = wp.radiusArc((x, y), radius)
    # Line back to center
    wp = wp.lineTo(0, 0)
    # Close the wire
    profile = wp.close()
    return profile

# Create sector profiles as closed wires
outer_sector = sector_wire(r_outer, sector_angle_rad)
inner_sector = sector_wire(r_inner, sector_angle_rad)
# Create the path as a wire
path = cq.Workplane('XY').center(rect_cx, rect_cy).rect(rect_w, rect_h, forConstruction=True).wire()

# Sweep the sectors along the path
outer_solid = outer_sector.sweep(path)
inner_solid = inner_sector.sweep(path)

result = outer_solid.cut(inner_solid).translate((translate_x, translate_y, translate_z)).rotate((0, 0, 0), (0, 0, 1), rotation_angle_deg)

result.val().exportStl('CTP.stl')