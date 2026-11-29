import cadquery as cq

# Dimensions
rect_width = 0.477273
rect_height = 0.2727275
tri_base = 0.204545
extrude_depth = 0.75

# Compute points
# Rectangle lower left
p1 = (-rect_width/2, 0)
# Rectangle lower right
p2 = (rect_width/2, 0)
# Rectangle upper right
p3 = (rect_width/2, rect_height)
# Triangle base right (centered on top edge)
tri_base_half = tri_base/2
tri_base_right = tri_base_half
tri_base_left = -tri_base_half
# Triangle base points (on top edge of rectangle)
p4 = (tri_base_right, rect_height)
p5 = (0, rect_height + ((tri_base/2) / (rect_width/2)) * rect_height if rect_width != 0 else rect_height + rect_height)  # triangle apex above center
top_apex_y = rect_height + (rect_width/2 - tri_base/2) * (rect_height/ (rect_width/2)) if rect_width != 0 else rect_height + rect_height
p5 = (0, rect_height + (rect_width/2 - tri_base/2) if rect_width != 0 else rect_height + rect_height)
# Triangle base left
p6 = (tri_base_left, rect_height)
# Rectangle upper left
p7 = (-rect_width/2, rect_height)

# For this pentagon: p1, p2, p3, p4, p5, p6, p7, p1 (but p3 to p4 is a small horizontal, p4 to p5 is up to the apex, p5 to p6 down to other base, p6 to p7, p7 to p1)
# But for a true pentagon as described: p1 (LL), p2 (LR), p3 (UR), p4 (triangle base right), p5 (apex), p6 (triangle base left), p7 (UL), then close to p1
# Better yet, define as:
# p1: (-rect_width/2, 0)         # Lower left
# p2: (rect_width/2, 0)          # Lower right
# p3: (rect_width/2, rect_height) # Rectangle top right
# p4: (tri_base/2, rect_height)   # Triangle base right
# p5: (0, rect_height + ((rect_width - tri_base)/2)) # Triangle apex (directly above center)
# p6: (-tri_base/2, rect_height)  # Triangle base left
# p7: (-rect_width/2, rect_height) # Rectangle top left

p1 = (-rect_width/2, 0)
p2 = (rect_width/2, 0)
p3 = (rect_width/2, rect_height)
p4 = (tri_base/2, rect_height)
p5 = (0, rect_height + ((rect_width - tri_base)/2))
p6 = (-tri_base/2, rect_height)
p7 = (-rect_width/2, rect_height)

profile_pts = [p1, p2, p3, p4, p5, p6, p7]

result = (
    cq.Workplane("XY")
    .polyline(profile_pts)
    .close()
    .extrude(extrude_depth)
)

result.val().exportStl("MCTS_with_Const.stl")