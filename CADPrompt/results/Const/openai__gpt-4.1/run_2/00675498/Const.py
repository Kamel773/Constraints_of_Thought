import cadquery as cq

# Dimensions
rect_width = 0.75
rect_height = 0.664347  # short edge
trap_height = 0.374227
trap_base_short = 0.280836  # base1 (shorter base, at top)
trap_base_long = 0.562673   # base2 (longer base, to attach to rectangle)
extrude_depth = rect_height

# Start a new 2D workplane
sketch = cq.Workplane("XY")

# Step 1: Draw rectangle (centered at origin)
# We'll align the rectangle so its bottom edge is at Y=0,
# and its longer side (width) is along X, short side (height) along Y
sketch = sketch.rect(rect_width, rect_height).translate((0, rect_height/2))

# Step 2: Draw right trapezoid
# - The longer base must be attached to the rectangle's top edge (Y=rect_height)
# - We'll make the trapezoid with its longer base (trap_base_long) coincident with the rectangle's top edge, left-aligned
# - The right angle is at the leftmost base vertex
#
# Trapezoid vertices (counterclockwise from bottom-left):
# V0: (x0, y0) = (-(trap_base_long/2), rect_height)
# V1: (x1, y1) = (-(trap_base_long/2), rect_height + trap_height)
# V2: (x2, y2) = (-(trap_base_long/2) + trap_base_short, rect_height + trap_height)
# V3: (x3, y3) = ((trap_base_long/2), rect_height)
#
# We'll place the longer base centered on the rectangle's top edge.
trap_x0 = -trap_base_long / 2
trap_y0 = rect_height
trap_x1 = trap_x0
trap_y1 = rect_height + trap_height
trap_x2 = trap_x0 + trap_base_short
trap_y2 = trap_y1
trap_x3 = trap_base_long / 2
trap_y3 = rect_height

# Build the trapezoid as a polyline
trapezoid_pts = [
    (trap_x0, trap_y0),
    (trap_x1, trap_y1),
    (trap_x2, trap_y2),
    (trap_x3, trap_y3),
    (trap_x0, trap_y0)
]

# Add the trapezoid to the sketch
sketch = sketch.polyline(trapezoid_pts).close()

# Step 4: Extrude the combined sketch
solid = sketch.extrude(extrude_depth)

# Export the solid to STL
solid.val().exportStl("Const.stl")