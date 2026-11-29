import cadquery as cq
import math

# Sector parameters
outer_radius = 0.18
inner_radius = 0.18 - 0.003  # Slightly smaller, margin is 0.003 units
sector_angle = 42  # degrees, minor sector

# Path rectangle parameters
rect_width = 0.0075
rect_height = 0.750037
rect_center_x = -0.00375
rect_center_y = 0

# 1. Create the sector profile on the XZ plane
def sector_sketch(radius):
    wp = cq.Workplane("XZ")
    # Start at (radius, 0)
    p0 = (radius, 0)
    # Arc to (radius*cos(theta), radius*sin(theta)), center at (0,0)
    theta_rad = math.radians(sector_angle)
    x1 = radius * math.cos(theta_rad)
    z1 = radius * math.sin(theta_rad)
    points = [p0, (x1, z1), (0, 0), p0]
    # Draw sector using three edges: arc, straight, straight
    result = wp.moveTo(*p0)
    result = result.radiusArc((x1, z1), -radius)
    result = result.lineTo(0, 0)
    result = result.close()
    return result

# 2. Create the path rectangle on XY plane, centered at (-0.00375, 0)
rect_p1 = (rect_center_x - rect_width / 2, rect_center_y - rect_height / 2)
rect_p2 = (rect_center_x + rect_width / 2, rect_center_y + rect_height / 2)

path = cq.Workplane("XY").moveTo(rect_center_x, rect_center_y)
path = path.rect(rect_width, rect_height, centered=True)
# Convert the rectangle to a wire for sweep path
path_wire = path.objects[0].wires()[0]

# 3. Sweep the outer sector profile along the rectangular path
outer_sector = sector_sketch(outer_radius)
solid = outer_sector.sweep(path_wire, multisection=False)

# 4. Create the inner (cutting) sector profile, same center, slightly smaller radius
inner_sector = sector_sketch(inner_radius)

# 5. Sweep the inner sector along the same rectangular path for cut
inner_solid = inner_sector.sweep(path_wire, multisection=False)

# 6. Cut inner_solid from solid to make hollow sector
hollow = solid.cut(inner_solid)

# 7. Transform: translate to (0.180047, -0.375015, 0), rotate 180 deg about Z
result = hollow.translate((0.180047, -0.375015, 0)).rotate((0, 0, 0), (0, 0, 1), 180)

result.val().exportStl("MCTS_with_Const.stl")
