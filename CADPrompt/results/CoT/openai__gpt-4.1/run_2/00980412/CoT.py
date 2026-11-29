import cadquery as cq

# Dimensions
base = 0.037173        # base length of the right triangle
height = 0.759401      # height of the right triangle
thickness = 0.015931   # extrusion thickness
wall = 0.008           # wall thickness for the hollow frame

# 2D outer right triangle points (start at origin)
outer_pts = [
    (0, 0),                 # right angle corner
    (base, 0),              # along x-axis
    (0, height),            # up y-axis
    (0, 0)                  # close the triangle
]

# 2D inner right triangle points (inset by 'wall'), calculated by offsetting the edges inward
# For a right triangle at (0,0), (base,0), (0,height):
# - Offset hypotenuse by wall parallel to its line
# - Offset base and height sides by wall

def offset_point(x, y, dx, dy, dist):
    """Offset point (x, y) perpendicular to (dx, dy) by dist units inward."""
    from math import sqrt
    length = sqrt(dx*dx + dy*dy)
    ox = -dy/length * dist
    oy = dx/length * dist
    return (x + ox, y + oy)

# Offset base
p0 = (wall, wall)  # move from (0,0) up and right by wall
# Offset vertical side
p1 = (base - wall, wall)
# Offset hypotenuse
hyp_dx = -base
hyp_dy = height
hyp_len = (hyp_dx**2 + hyp_dy**2)**0.5
hyp_unit_x = hyp_dx / hyp_len
hyp_unit_y = hyp_dy / hyp_len
# Offset inward along hypotenuse
p2_x = wall * hyp_unit_y + (0)
p2_y = -wall * hyp_unit_x + (height - wall)
p2 = (p2_x, p2_y)

inner_pts = [p0, p1, p2, p0]

# Create the sketch
tri = (
    cq.Workplane("XY")
    .polyline(outer_pts).close()
    .polyline(inner_pts).close()
    .extrude(thickness)
)

tri.val().exportStl("CoT.stl")
