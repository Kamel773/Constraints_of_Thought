import cadquery as cq

# Dimensions
d1 = 0.470339   # diameter of main cylinder
h1 = 0.75       # height of main cylinder
d2 = 0.152542   # diameter of second cylinder
h2 = 0.082627   # height of second cylinder
d3 = 0.075981   # diameter of third cylinder
h3 = 0.190678   # height of third cylinder
padding = 0.247881  # padding from edge

# Main cylinder
main_cyl = cq.Workplane('XY').circle(d1/2).extrude(h1)

# Calculate center offset for the smaller cylinders
# The distance from center to edge is (d1/2), so position is:
# offset = (d1/2) - padding
offset = (d1 / 2) - padding

# Place the second cylinder on the bottom face (z=0), offset along X
second_cyl = (
    cq.Workplane('XY')
      .center(offset, 0)
      .circle(d2/2)
      .extrude(h2)
)

# Third cylinder is concentric with second cylinder, starts at the top of second cylinder
third_cyl = (
    cq.Workplane('XY')
      .center(offset, 0)
      .transformed(offset=(0,0,h2))
      .circle(d3/2)
      .extrude(h3)
)

# Combine all parts
assembly = main_cyl.union(second_cyl).union(third_cyl)

# Rotate the assembly -90 degrees around Y axis
assembly = assembly.rotate((0,0,0), (0,1,0), -90)

# Export as STL
assembly.val().exportStl("CoT.stl")
