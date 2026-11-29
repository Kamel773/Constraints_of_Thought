import cadquery as cq

# Parameters
d_cyl = 0.02262      # Diameter of cylinder
h_cyl = 0.75         # Height of cylinder
d_hole = 0.015476    # Diameter of holes
r_cyl = d_cyl / 2

# Distances from each edge (cylinder base) for holes
h_top_hole = h_cyl - 0.004167    # Near the top (from base)
h_bot_hole_1 = 0.123228          # Near the bottom (from base)
h_bot_hole_2 = 0.06399           # Slightly closer to center (from base)

# Create main cylinder
cyl = cq.Workplane("XY").circle(r_cyl).extrude(h_cyl)

# All holes are through the diameter (perpendicular to cylinder axis)
# We'll place holes along the Y axis (through the center at Y=0)
# Position the holes at their specified distances from the base

# Top hole
cyl = cyl.faces(" >Z").workplane(origin=(0,0,0)).transformed(offset=(0,0,h_top_hole)).hole(d_hole)

# Bottom hole 1
cyl = cyl.faces(" >Z").workplane(origin=(0,0,0)).transformed(offset=(0,0,h_bot_hole_1)).hole(d_hole)

# Bottom hole 2
cyl = cyl.faces(" >Z").workplane(origin=(0,0,0)).transformed(offset=(0,0,h_bot_hole_2)).hole(d_hole)

# Optional: Rotate and translate for 'proper orientation' if needed
# For example, lay cylinder along X axis instead of Z axis
# (If you want to keep it standing, comment out next line)
cyl = cyl.rotate((0,0,0),(1,0,0),90)

# Export to STL
cyl.val().exportStl("CoT_RS.stl")
