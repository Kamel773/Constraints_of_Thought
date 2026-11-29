import cadquery as cq
import math

# Parameters
d_cylinder = 1.5        # Diameter of main cylinder
h_cylinder = 0.375      # Height of main cylinder
d_center_hole = 0.1875  # Diameter of central hole
d_small_hole = 0.1125   # Diameter of small holes
r_holes = 0.24375       # Radial offset for small holes
num_small_holes = 3

# Create the main cylinder
result = cq.Workplane("XY").circle(d_cylinder/2).extrude(h_cylinder)

# Central hole (through all)
result = result.faces("<Z").workplane().hole(d_center_hole)

# Array for the 3 small holes, arranged triangularly
angles = [0, 120, 240]  # Degrees between holes
for angle in angles:
    x = r_holes * math.cos(math.radians(angle))
    y = r_holes * math.sin(math.radians(angle))
    result = result.faces("<Z").workplane().pushPoints([(x, y)]).hole(d_small_hole)

# Export result
result.val().exportStl("CoT_RS.stl")