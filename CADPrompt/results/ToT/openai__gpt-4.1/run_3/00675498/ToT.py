import cadquery as cq

# Rectangle dimensions
rect_length = 0.75
rect_width = 0.664347

# Trapezoid dimensions
trap_height = 0.374227
trap_base1 = 0.280836  # shorter base (top)
trap_base2 = 0.562673  # longer base (bottom)

# Start a workplane at the origin
result = cq.Workplane("XY")

# Draw rectangle at origin (centered)
rect = result.rect(rect_length, rect_width, forConstruction=False)

# Calculate where to attach the trapezoid
# We'll choose to attach the trapezoid to the right side of the rectangle
# Rectangle is centered at (0,0), so right edge x = rect_length/2
rect_right_x = rect_length / 2

# Trapezoid points (attach longer base to rectangle right edge)
# We'll align the longer base (trap_base2) to the rectangle's right edge
# Place the trapezoid so that its longer base is flush with the rectangle's right edge and vertically centered
trap_y0 = -trap_base2 / 2  # bottom left y
trap_y1 = trap_base2 / 2   # bottom right y
trap_y2 = trap_base1 / 2   # top right y
trap_y3 = -trap_base1 / 2  # top left y

# The four points of the trapezoid
trap_pts = [
    (rect_right_x, trap_y0),  # bottom left (attached to rectangle)
    (rect_right_x, trap_y1),  # bottom right (attached to rectangle)
    (rect_right_x + trap_height, trap_y2),  # top right (protrudes out)
    (rect_right_x + trap_height, trap_y3),  # top left (protrudes out)
]

# Make the combined sketch
sketch = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .polyline(trap_pts + [trap_pts[0]]) # close the trapezoid
    .consolidateWires()
)

# Extrude the sketch
solid = sketch.extrude(rect_width)

# Export to STL
solid.val().exportStl("ToT.stl")