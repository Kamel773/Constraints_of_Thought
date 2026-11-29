import cadquery as cq

# Dimensions
d1 = 0.470339  # diameter of main cylinder
h1 = 0.75      # height of main cylinder
d2 = 0.152542  # diameter of second cylinder
h2 = 0.082627  # height of second cylinder
d3 = 0.075981  # diameter of third cylinder
h3 = 0.190678  # height of third cylinder
padding = 0.247881  # padding from edge for second & third cylinders

# Calculate offset from center so second cylinder is 'below center' by required amount
# The edge of the main cylinder is at d1/2, so offset from center is:
offset = (d1 / 2) - padding

# Base cylinder
main_cyl = cq.Workplane("XY").circle(d1/2).extrude(h1)

# Second cylinder (protrudes from bottom face, offset below center in Y-direction)
second_cyl = (
    cq.Workplane("XY")
    .workplane(offset=0)
    .center(0, -offset)
    .circle(d2/2)
    .extrude(h2)
)

# Third cylinder (concentric with second cylinder, protrudes further from base)
third_cyl = (
    cq.Workplane("XY")
    .workplane(offset=h2)
    .center(0, -offset)
    .circle(d3/2)
    .extrude(h3)
)

# Combine all cylinders
result = main_cyl.union(second_cyl).union(third_cyl)

# Rotate the assembly by -90 degrees around Y-axis (about the origin)
result = result.rotate((0,0,0), (0,1,0), -90)

# Export to STL as requested
result.val().exportStl("CoT_RS.stl")
