import cadquery as cq

# Dimensions for the larger rectangle (door)
large_len = 0.416808
large_wid = 0.033235
large_height = 0.75

# Dimensions for the smaller rectangle (hinge)
small_len = 0.211685
small_wid = 0.065736
small_height = 0.411987

# Padding from the base of the large rectangle
padding = 0.0065309

# Create the large rectangle (door) in the XY plane, extruded upward (Z)
large_rect = cq.Workplane("XY").center(0, 0).rect(large_len, large_wid).extrude(large_height)

# The hinge (small rectangle) is to be centered with the door and perpendicular.
# It is to be in the YZ plane, rotated 90 deg around Z from the XY plane.
# Start with a rectangle in the XY plane
small_rect = cq.Workplane("XY").center(0, 0).rect(small_len, small_wid).extrude(small_height)

# Now, rotate small rectangle 90 deg around Z axis to put its length along Y and width along X
small_rect = small_rect.rotate((0,0,0), (0,0,1), 90)

# The center of both rectangles is at (0,0,0). We need to position the small rectangle so that
# its "bottom" face is at a padding distance above the base of the large rectangle, and its
# length edge is flush to the large rectangle's length edge (i.e., the rectangles are connected at one edge)
# 
# The large rectangle's top face is at z = +large_height/2, bottom at z = -large_height/2
# The small rectangle's bottom face: let's align it to z = -large_height/2 + padding
# So, translate the small rectangle along Z so its base is at that height:
small_rect = small_rect.translate((0, 0, -large_height/2 + padding + small_height/2))

# Now, the small rectangle's length (now along Y) must be flush with one edge of the large rectangle along X.
# The large rectangle has width 'large_wid' centered at X=0, so its edge is at X = +large_wid/2.
# The small rectangle's width (now along X) is 'small_wid', so to make the edge flush, move
# the center of the small rectangle to X = large_wid/2 + small_wid/2
x_shift = (large_wid/2) + (small_wid/2)
small_rect = small_rect.translate((x_shift, 0, 0))

# Fuse the two solids
result = large_rect.union(small_rect)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")