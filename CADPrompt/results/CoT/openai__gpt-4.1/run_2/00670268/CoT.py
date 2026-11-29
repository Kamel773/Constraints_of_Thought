import cadquery as cq

# Dimensions
main_diam = 0.470339
main_height = 0.75
small_diam = 0.152542  # 1/4 main diameter
small_height = 0.082627  # 1/8 main height
third_diam = 0.075981  # 1/2 small diameter
third_height = 0.190678  # 2x small height
padding = 0.247881

# Calculate positioning for the smaller cylinder (offset from center)
# The center-to-edge distance on main cylinder: (main_diam/2)
# The center-to-edge distance on small cylinder: (small_diam/2)
# Place so edge of small cylinder is padding away from edge of main cylinder:
offset = (main_diam/2) - padding - (small_diam/2)

# Start with main cylinder at z=0 (base at z=0, top at z=main_height)
main_cyl = cq.Workplane("XY").circle(main_diam/2).extrude(main_height)

# Add small cylinder, protruding from the top face, offset in X by 'offset' (slightly below center)
assembly = main_cyl.union(
    cq.Workplane("XY")
      .workplane(offset=main_height)  # Move up to top face
      .transformed(offset=(offset, 0, 0))
      .circle(small_diam/2)
      .extrude(small_height)
)

# Add third, concentric cylinder on top of the second cylinder
# It is concentric with the small cylinder, so same offset
assembly = assembly.union(
    cq.Workplane("XY")
      .workplane(offset=main_height + small_height)  # Move up to top of second cylinder
      .transformed(offset=(offset, 0, 0))
      .circle(third_diam/2)
      .extrude(third_height)
)

# Rotate the whole assembly by -90 degrees about Y axis
done = assembly.rotate((0,0,0), (0,1,0), -90)

# Export as STL
done.val().exportStl("CoT.stl")
