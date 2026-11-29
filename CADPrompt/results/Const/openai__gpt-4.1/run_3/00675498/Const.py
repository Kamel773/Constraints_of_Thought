import cadquery as cq

# Step 1: Define rectangle dimensions
rect_width = 0.75
rect_height = 0.664347  # Also the extrusion depth

# Step 2: Define trapezoid dimensions
trap_base1 = 0.280836  # short base
trap_base2 = 0.562673  # long base (will attach to rectangle)
trap_height = 0.374227

# Create a new workplane for the 2D sketch
wp = cq.Workplane("XY")

# Draw the rectangle with lower left at (0, 0)
wp = wp.moveTo(0, 0).rect(rect_width, rect_height, centered=False)

# Step 3: Positioning the trapezoid
# Attach the longer base of the trapezoid (trap_base2) to the top of the rectangle (the short side)
# We align the trapezoid so its longer base coincides with the top edge of the rectangle
# Let's place the longer base of the trapezoid centered with respect to the rectangle's width
trap_base2_start_x = (rect_width - trap_base2) / 2
trap_base2_end_x = trap_base2_start_x + trap_base2
rect_top_y = rect_height

# The trapezoid's short base will be above the rectangle, parallel to the longer base
trap_base1_start_x = (rect_width - trap_base1) / 2
trap_base1_end_x = trap_base1_start_x + trap_base1
trap_top_y = rect_height + trap_height

# Sketch the trapezoid: four points in order, clockwise
trapezoid_pts = [
    (trap_base2_start_x, rect_top_y),                 # bottom left (on rectangle top)
    (trap_base2_end_x, rect_top_y),                   # bottom right (on rectangle top)
    (trap_base1_end_x, trap_top_y),                   # top right
    (trap_base1_start_x, trap_top_y),                 # top left
]

# Step 4: Combine rectangle and trapezoid into a single wire
# Start the profile at (0, 0) (bottom left of rectangle)
profile_pts = [
    (0, 0),
    (rect_width, 0),
    (rect_width, rect_height),
    (trap_base2_end_x, rect_top_y),
    (trap_base1_end_x, trap_top_y),
    (trap_base1_start_x, trap_top_y),
    (trap_base2_start_x, rect_top_y),
    (0, rect_height),
    (0, 0)
]

# Make the closed profile
profile = cq.Workplane("XY").polyline(profile_pts).close()

# Step 5: Extrude the profile
solid = profile.extrude(rect_height)

# Export as STL
solid.val().exportStl("Const.stl")