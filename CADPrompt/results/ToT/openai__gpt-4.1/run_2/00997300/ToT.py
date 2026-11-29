import cadquery as cq
import math

# Parameters
d_outer = 1.5           # Outer diameter of cylinder
h = 0.375               # Height of cylinder
d_central = 0.1875      # Diameter of central hole
d_small = 0.1125        # Diameter of small holes
r_small = 0.24375       # Radius from center to small holes

# Create base cylinder
cylinder = cq.Workplane("XY").circle(d_outer / 2).extrude(h)

# Cut central hole
cylinder = cylinder.faces("<Z").workplane().hole(d_central)

# Calculate positions for 3 small holes (120 degrees apart)
angle_step = 360 / 3
for i in range(3):
    angle_deg = i * angle_step
    angle_rad = math.radians(angle_deg)
    x = r_small * math.cos(angle_rad)
    y = r_small * math.sin(angle_rad)
    cylinder = cylinder.faces("<Z").workplane().transformed(offset=(x, y, 0)).hole(d_small)

# Export to STL
cylinder.val().exportStl("ToT.stl")