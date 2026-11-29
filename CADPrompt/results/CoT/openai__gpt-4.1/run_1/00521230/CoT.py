import cadquery as cq

# Dimensions
d_cyl = 0.02262           # Cylinder diameter
h_cyl = 0.75              # Cylinder height
d_hole = 0.015476         # Hole diameter
r_cyl = d_cyl / 2         # Cylinder radius

# Hole positions (distances from edges along cylinder axis)
dist_top = 0.004167       # Distance from top edge to center of top hole
dist_bottom1 = 0.123228   # Distance from bottom edge to center of first bottom hole
dist_bottom2 = 0.06399    # Distance from bottom edge to center of second bottom hole

# Calculate Z positions (CadQuery uses Z-up, cylinder base at z=0)
z_top = h_cyl - dist_top
z_bottom1 = dist_bottom1
z_bottom2 = dist_bottom2

# For visual clarity, let's place the holes at 120 degree intervals around the circumference
import math
angle1 = 0                # Top hole at 0 deg
angle2 = 120 * math.pi/180 # First bottom hole at 120 deg
angle3 = 240 * math.pi/180 # Second bottom hole at 240 deg

# Radial position (offset from center to maximize hole through)
hole_radial_offset = r_cyl - d_hole/2 - 0.001  # Leave a small wall

# X, Y positions for each hole
x1 = hole_radial_offset * math.cos(angle1)
y1 = hole_radial_offset * math.sin(angle1)
z1 = z_top

x2 = hole_radial_offset * math.cos(angle2)
y2 = hole_radial_offset * math.sin(angle2)
z2 = z_bottom1

x3 = hole_radial_offset * math.cos(angle3)
y3 = hole_radial_offset * math.sin(angle3)
z3 = z_bottom2

# Create main cylinder
result = cq.Workplane("XY").circle(r_cyl).extrude(h_cyl)

# Cut the three holes
for (x, y, z) in [ (x1, y1, z1), (x2, y2, z2), (x3, y3, z3) ]:
    result = result.faces('>Z').workplane(origin=(0,0,0)).center(x, y).transformed(offset=(0,0,z), rotate=(90,0,0)).hole(d_hole, h_cyl)

# Rotate and translate for proper orientation (example: rotate 90 deg about X and move to origin)
result = result.rotate((0,0,0), (1,0,0), 90)
result = result.translate((-r_cyl, -r_cyl, 0))

# Export as STL
result.val().exportStl("CoT.stl")
