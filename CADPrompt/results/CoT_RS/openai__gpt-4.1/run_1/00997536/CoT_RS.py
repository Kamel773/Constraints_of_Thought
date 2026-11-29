import cadquery as cq

# Parameters
d_cylinder = 0.988192  # diameter of the cylinder
h_cylinder = 0.75      # height of the cylinder
d_octagon = 0.79436    # diameter across flats (distance between two opposite sides) of the octagon
num_sides = 8          # number of sides for the regular octagon

# 1. Create the main cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(d_cylinder / 2)
    .extrude(h_cylinder)
)

# 2. Create the regular octagon hole
# The 'polygon' method uses the circumscribed circle,
# but our diameter is across flats (inscribed), so we need to calculate the correct radius.
import math
# For a regular octagon, the radius of the circumscribed circle (R) is:
# R = d_octagon / (2 * math.cos(math.pi / num_sides))
# But CadQuery's polygon() takes the circumscribed radius.
R_octagon = d_octagon / (2 * math.cos(math.pi / num_sides))

# Cut the octagonal hole
result = (
    cylinder
    .faces('>Z')  # Select the top face
    .workplane(centerOption="CenterOfMass")
    .polygon(num_sides, 2 * R_octagon)
    .cutBlind(-h_cylinder)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")