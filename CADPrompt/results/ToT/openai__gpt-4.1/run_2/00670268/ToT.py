import cadquery as cq

# Dimensions
main_height = 0.75
main_dia = 0.470339

small_height = 0.082627      # 1/8 of main_height
small_dia = 0.152542         # 1/4 of main_dia

third_height = 0.190678      # 2x small_height
third_dia = 0.075981         # 1/2 of small_dia

padding = 0.247881           # padding from edge of main cylinder

# Compute offset for the smaller cylinders (from center of main cylinder)
# The distance from center to edge is main_dia / 2
# Place the second cylinder at (main_dia / 2) - (small_dia / 2) - padding
center_offset = (main_dia / 2) - (small_dia / 2) - padding

# Start with the main cylinder (centered at origin)
result = cq.Workplane("XY").circle(main_dia/2).extrude(main_height)

# The base of the main cylinder is at Z=0, top at Z=main_height
# Position the second (smaller) cylinder so its base touches the main cylinder's base,
# and is offset in X by center_offset
result = result.union(
    cq.Workplane("XY")
      .workplane(offset=0)
      .center(center_offset, 0)
      .circle(small_dia/2)
      .extrude(small_height)
)

# The third (smallest) cylinder is concentric with the second and protrudes outward
# Place it on top of the second cylinder
result = result.union(
    cq.Workplane("XY")
      .workplane(offset=small_height)
      .center(center_offset, 0)
      .circle(third_dia/2)
      .extrude(third_height)
)

# Rotate the whole assembly -90 degrees around the Y axis
result = result.rotate((0,0,0), (0,1,0), -90)

# Save to STL
result.val().exportStl("ToT.stl")