import cadquery as cq

# Dimensions
h1 = 0.248985  # height of first (main) cylinder
h2 = 0.220645  # height of second (middle) cylinder
h3 = 0.070261  # height of third (top) cylinder
d1 = 0.192096  # diameter of first cylinder
d2 = 0.13302   # diameter of second cylinder
d3 = 0.250707  # diameter of third cylinder
hole_dia = 0.098666
hole_height = h1 + h2 + h3  # = 0.539891

# 1. Create the first cylinder (base)
base = cq.Workplane("XY").circle(d1 / 2).extrude(h1)

# 2. Create the second cylinder (middle), and position it under the base
# The base of the second cylinder must connect concentrically to the bottom of the first cylinder.
# So, it is placed below the first cylinder, i.e., translated by -h2 along Z.
middle = (
    cq.Workplane("XY")
    .circle(d2 / 2)
    .extrude(h2)
    .translate((0, 0, -h2))
)

# 3. Create the third cylinder (top), and connect it on top of the second cylinder
# The base of the third cylinder coincides with the top of the second cylinder (which is at Z=0 after translation)
top = (
    cq.Workplane("XY")
    .circle(d3 / 2)
    .extrude(h3)
    .translate((0, 0, h1))
)

# 4. Combine the three cylinders
assembly = base.union(middle).union(top)

# 5. Cut a centered hole all the way through the stack
assembly = assembly.faces("<Z").workplane(centerOption="CenterOfBoundBox").hole(hole_dia, depth=hole_height)

# 6. Export
assembly.val().exportStl("MCTS.stl")