import cadquery as cq

# Step 1: Define dimensions
rect_width = 1.30586
rect_height = 0.616516
plate_total_height = 1.25576
extrude_height = 0.023051

# Triangle on top
tri_base = rect_width
tri_height = plate_total_height - rect_height  # = 0.639244

# Cut triangles (bottom corners)
cut_base = 0.019678
cut_height = 0.101205

# Step 2: Build the 2D pentagon profile using a wire
# Rectangle base points
p0 = (0, 0)  # bottom left
p1 = (rect_width, 0)  # bottom right
p2 = (rect_width, rect_height)  # top right
p3 = (0, rect_height)  # top left

# Triangle apex (centered above the rectangle)
tri_apex_x = rect_width / 2
tri_apex_y = rect_height + tri_height  # = plate_total_height
tri_apex = (tri_apex_x, tri_apex_y)

# Cut bottom-left triangle points
cut_left_p1 = p0
cut_left_p2 = (p0[0] + cut_base, p0[1])
cut_left_p3 = (p0[0], p0[1] + cut_height)

# Cut bottom-right triangle points
cut_right_p1 = p1
cut_right_p2 = (p1[0] - cut_base, p1[1])
cut_right_p3 = (p1[0], p1[1] + cut_height)

# Build main polygon (pentagon with corner chamfers)
# Start at bottom-left, skip the cut triangle, go up the left, across top, triangle, down right, skip cut, close
polygon_pts = [
    (p0[0] + cut_base, p0[1]),                             # after cut left
    (p3[0], p3[1]),                                       # up left
    tri_apex,                                             # triangle apex
    (p2[0], p2[1]),                                       # top right
    (p1[0] - cut_base, p1[1]),                            # before cut right
    (p1[0] - cut_base, p1[1]),                            # to bottom right base
    (p1[0], p1[1] + cut_height),                          # up for cut right
    (p0[0], p0[1] + cut_height),                          # up for cut left
    (p0[0] + cut_base, p0[1])                             # close
]

# Actually, to fully represent the pentagon with the corner cuts, we should build the profile as:
polygon_pts = [
    (p0[0] + cut_base, p0[1]),           # start after left cut
    (p3[0], p3[1]),                      # top left
    tri_apex,                            # triangle apex
    (p2[0], p2[1]),                      # top right
    (p1[0] - cut_base, p1[1]),           # before right cut
    (p1[0], p1[1] + cut_height),         # up for right cut
    (p0[0], p0[1] + cut_height),         # up for left cut
]

# Step 3: Build the 2D sketch
result = (
    cq.Workplane("XY")
    .polyline(polygon_pts)
    .close()
    .extrude(extrude_height)
)

# Step 6: Rotate by -90 degrees about Z
result = result.rotate((0,0,0), (0,0,1), -90)

# Step 7: Move center to (0.605354, -0.75, 0)
# Find original center
bbox = result.val().BoundingBox()
center_x = (bbox.xmax + bbox.xmin) / 2
center_y = (bbox.ymax + bbox.ymin) / 2
center_z = (bbox.zmax + bbox.zmin) / 2

delta_x = 0.605354 - center_x
delta_y = -0.75 - center_y
delta_z = 0 - center_z

result = result.translate((delta_x, delta_y, delta_z))

# Export
result.val().exportStl("Const.stl")