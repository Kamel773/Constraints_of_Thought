import cadquery as cq
# This code revises the previous attempt after checker feedback.
# The main top profile must be a rectangle (not a square), size 1.1056 x 1.22951 units (length x width).
# Each side rectangle (tab) is centered along the Y axis (horizontal centerline of the main rectangle).
# Each tab projects out from the left and right sides, with dimensions: length (from side outwards) = rect_length = 1.76342, height (vertical) = rect_height = 2*rect_width = 0.737704.
# The tab's width (attached to the face) is rect_height; the tab's length is rect_length, extending out from the side.
# Extrude the entire closed 2D profile 0.122951 units.

main_length = 1.1056
main_width = 1.22951
rect_length = 1.76342
rect_width = 0.368852
rect_height = 2 * rect_width
extrude_depth = 0.122951

# Compute corners for main rectangle (centered at origin)
hw = main_width / 2
hl = main_length / 2
# Tab y extents (vertical):
tab_half_height = rect_height / 2
# Tab left x origin (starts at left edge of main), right at right edge
# Tabs are rectangles projecting out from the left and right edges

poly_pts = []
# Start at top left of main rectangle
poly_pts.append((-hl, hw))
# Go to top right of main rectangle
poly_pts.append((hl, hw))
# Go to right tab: up to top of right tab
poly_pts.append((hl, tab_half_height))
poly_pts.append((hl + rect_length, tab_half_height))
poly_pts.append((hl + rect_length, -tab_half_height))
poly_pts.append((hl, -tab_half_height))
# Down to bottom right of main rectangle
poly_pts.append((hl, -hw))
# Go to bottom left of main rectangle
poly_pts.append((-hl, -hw))
# Go to left tab: down to bottom of left tab
poly_pts.append((-hl, -tab_half_height))
poly_pts.append((-hl - rect_length, -tab_half_height))
poly_pts.append((-hl - rect_length, tab_half_height))
poly_pts.append((-hl, tab_half_height))
# Back to starting point (auto-closed by polyline)

result = cq.Workplane('XY').polyline(poly_pts).close().extrude(extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")
