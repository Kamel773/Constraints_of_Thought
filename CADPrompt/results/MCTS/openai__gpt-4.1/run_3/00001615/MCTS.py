import cadquery as cq

# Dimensions
cyl_height = 1.5
cyl_diameter = 0.6
cyl_radius = cyl_diameter / 2

rect_length = 0.235   # along x (about 1/4 diameter)
rect_width = cyl_diameter  # along y (equal to diameter)
rect_cut_depth = 0.292    # cut depth (about 1/5 height)

# 1. Create the base cylinder
result = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# 2. Sketch rectangle on top face, centered along the diameter
# The rectangle should be centered left/right (y), and start at top center (x=0), extending along x (length)
# To do this, center the rectangle at (x=rect_length/2, y=0), so its left edge aligns with x=0 (center of top face)
rect_center_x = rect_length / 2

# 3. Cut the rectangle downward
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .center(rect_center_x, 0)
    .rect(rect_length, rect_width, centered=False)
    .cutBlind(-rect_cut_depth)
)

# Export as STL
result.val().exportStl("MCTS.stl")