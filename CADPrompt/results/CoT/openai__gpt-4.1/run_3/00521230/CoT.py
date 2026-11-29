import cadquery as cq

# Cylinder parameters
cyl_diam = 0.02262  # diameter
cyl_height = 0.75   # height

# Hole parameters
hole_diam = 0.015476

# Edge offsets for holes
# Top hole: 0.004167 units from top edge
# Bottom holes: 0.123228 and 0.06399 units from bottom edge, both slightly closer to center

# Compute Z positions for holes
z_top = cyl_height/2 - 0.004167  # Near top face
z_bottom1 = -cyl_height/2 + 0.123228  # First bottom hole
z_bottom2 = -cyl_height/2 + 0.06399   # Second bottom hole

# For simplicity, arrange holes at 120-degree intervals around the cylinder
import math
angle1 = 0
angle2 = 120
angle3 = 240
radius_hole = (cyl_diam - hole_diam)/2 - 0.001  # Slightly within wall

# Calculate X, Y positions
x1 = radius_hole * math.cos(math.radians(angle1))
y1 = radius_hole * math.sin(math.radians(angle1))
z1 = z_top

x2 = radius_hole * math.cos(math.radians(angle2))
y2 = radius_hole * math.sin(math.radians(angle2))
z2 = z_bottom1

x3 = radius_hole * math.cos(math.radians(angle3))
y3 = radius_hole * math.sin(math.radians(angle3))
z3 = z_bottom2

# Start modeling
result = (
    cq.Workplane("XY")
    .circle(cyl_diam/2).extrude(cyl_height)
    # Add top hole
    .faces('>Z').workplane(centerOption='CenterOfMass').transformed(offset=(x1, y1, 0)).hole(hole_diam, depth=cyl_height)
    # Add first bottom hole
    .faces('<Z').workplane(centerOption='CenterOfMass').transformed(offset=(x2, y2, 0)).hole(hole_diam, depth=cyl_height)
    # Add second bottom hole
    .faces('<Z').workplane(centerOption='CenterOfMass').transformed(offset=(x3, y3, 0)).hole(hole_diam, depth=cyl_height)
)

# Rotate and translate for orientation: e.g., lay the cylinder along the X axis
result = result.rotate((0,0,0), (0,1,0), 90)  # Rotate 90 deg about Y to X axis

# Export to STL
result.val().exportStl("CoT.stl")
