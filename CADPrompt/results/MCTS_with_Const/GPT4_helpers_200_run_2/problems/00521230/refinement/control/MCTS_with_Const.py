import cadquery as cq
import math

# Cylinder parameters
d_cyl = 0.02262
h_cyl = 0.75
r_cyl = d_cyl / 2

# Hole parameters
d_hole = 0.015476
r_hole = d_hole / 2

# Edge distances (from nearest cylinder end)
hole1_edge = 0.004167  # from top edge (z=+h_cyl/2)
hole2_edge = 0.123228  # from bottom edge (z=-h_cyl/2)
hole3_edge = 0.06399   # from bottom edge (z=-h_cyl/2)

# Hole Z positions
z_hole1 = (h_cyl/2) - hole1_edge
z_hole2 = -(h_cyl/2) + hole2_edge
z_hole3 = -(h_cyl/2) + hole3_edge

# Angles for holes around circumference
# Top hole at angle 0 deg; bottom holes at 120 and 240 deg
hole_angles = [0, 120, 240]

# Start with main cylinder
result = cq.Workplane("XY").circle(r_cyl).extrude(h_cyl, both=False)

# Top hole (near top edge, angle 0)
x1 = (r_cyl - 1e-5) * math.cos(math.radians(0))
y1 = (r_cyl - 1e-5) * math.sin(math.radians(0))
result = result.faces("<Z").workplane(offset=z_hole1 + h_cyl/2).center(x1, y1).hole(d_hole)

# Bottom two holes (angles 120 and 240)
x2 = (r_cyl - 1e-5) * math.cos(math.radians(120))
y2 = (r_cyl - 1e-5) * math.sin(math.radians(120))
result = result.faces("<Z").workplane(offset=z_hole2 + h_cyl/2).center(x2, y2).hole(d_hole)

x3 = (r_cyl - 1e-5) * math.cos(math.radians(240))
y3 = (r_cyl - 1e-5) * math.sin(math.radians(240))
result = result.faces("<Z").workplane(offset=z_hole3 + h_cyl/2).center(x3, y3).hole(d_hole)

# Rotate cylinder so its axis is along X (lays on its side), then translate so bottom is at Z=0
result = result.rotate((0,0,0), (1,0,0), 90)
result = result.translate((0, h_cyl/2, 0))

result.val().exportStl("MCTS_with_Const.stl")
