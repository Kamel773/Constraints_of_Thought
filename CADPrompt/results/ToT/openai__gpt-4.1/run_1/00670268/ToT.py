import cadquery as cq
from math import radians

# Dimensions
large_cyl_height = 0.75
large_cyl_diam = 0.470339
large_cyl_radius = large_cyl_diam / 2

small_cyl_height = 0.082627
small_cyl_diam = 0.152542
small_cyl_radius = small_cyl_diam / 2

inner_cyl_height = 0.190678
inner_cyl_diam = 0.075981
inner_cyl_radius = inner_cyl_diam / 2

padding = 0.247881

# Calculate offset from center for the second and third cylinders
# The offset is along the x-axis, from the center of the large cylinder
# distance from center to pad: (large_cyl_radius - padding)
small_cyl_x = (large_cyl_radius - padding)

# Create the large cylinder (base at z=0)
result = cq.Workplane("XY").circle(large_cyl_radius).extrude(large_cyl_height)

# Add the second cylinder (small), positioned below center, attached to the bottom face
result = result.union(
    cq.Workplane("XY")
      .center(small_cyl_x, 0)
      .circle(small_cyl_radius)
      .extrude(small_cyl_height)
)

# Add the third (inner) cylinder, concentric with the second, protruding outward
result = result.union(
    cq.Workplane("XY")
      .center(small_cyl_x, 0)
      .circle(inner_cyl_radius)
      .extrude(inner_cyl_height)
)

# Rotate the entire assembly by -90 degrees around the Y axis
result = result.rotate((0,0,0), (0,1,0), -90)

# Export as STL
result.val().exportStl("ToT.stl")