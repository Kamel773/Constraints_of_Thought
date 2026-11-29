import cadquery as cq
from math import atan2, degrees, radians, sin, cos

# Cylinder dimensions
cyl_diameter = 0.375
cyl_radius = cyl_diameter / 2
cyl_height = 0.691189
cut_top_len = 0.208765

# 1. Create the cylinder
cyl = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# 2. Define the cutting wedge
overshoot = 0.1  # extra material to ensure full cut

# Bottom points (z=0)
A = (-cyl_radius - overshoot, -cyl_radius - overshoot, 0)  # left base, overshoot out in Y
B = (cyl_radius + overshoot, -cyl_radius - overshoot, 0)   # right base
C = (cyl_radius + overshoot, cyl_radius + overshoot, 0)    # right base, positive Y
D = (-cyl_radius - overshoot, cyl_radius + overshoot, 0)   # left base

# Top points (z=cyl_height)
E = (-cyl_radius + cut_top_len, -cyl_radius - overshoot, cyl_height)  # along top edge (Y- side)
F = (-cyl_radius + cut_top_len, cyl_radius + overshoot, cyl_height)  # along top edge (Y+ side)
G = (cyl_radius + overshoot, cyl_radius + overshoot, cyl_height)     # top right (Y+)
H = (cyl_radius + overshoot, -cyl_radius - overshoot, cyl_height)    # top right (Y-)

# Instead of trying to create two open profiles and loft them, 
# create a single closed wire for each face, and then use loft.
# Loft requires at least two separate workplanes, each containing a closed wire (face).

# Make bottom face wire
bottom_profile = [A[:2], B[:2], C[:2], D[:2], A[:2]]
# Make top face wire
top_profile = [E[:2], F[:2], G[:2], H[:2], E[:2]]

wedge = (
    cq.Workplane("XY")
    .polyline(bottom_profile).close()
    .workplane(offset=cyl_height)
    .polyline(top_profile).close()
    .loft(combine=True)
)

# 3. Subtract the wedge to slice off ~1/3 of the cylinder
result = cyl.cut(wedge)

# 5. Export to STL
result.val().exportStl("MCTS.stl")