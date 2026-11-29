import cadquery as cq

# First trapezoid parameters
base1 = 1.11043
top1 = 0.55953
height1 = 0.625913
width1 = 1.0011

# Second trapezoid parameters
base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835

# Helper function to make a right trapezoid profile in the X-Y plane with the right side vertical
def right_trapezoid(base, top, height):
    # Vertices: bottom left (0,0), bottom right (base,0), top right (base, height), top left (base - top, height)
    pts = [
        (0, 0),
        (base, 0),
        (base, height),
        (base - top, height),
        (0, 0)
    ]
    return cq.Workplane("XY").polyline(pts).close()

# 1. Sketch first right trapezoid
trapezoid1 = right_trapezoid(base1, top1, height1)

# 2. Extrude first trapezoid
solid1 = trapezoid1.extrude(width1)

# 3. Sketch second right trapezoid on a new plane
trapezoid2_profile = right_trapezoid(base2, top2, height2)

# 4. Extrude second trapezoid
solid2 = trapezoid2_profile.extrude(width2)

# 5. Align and attach second trapezoid to first
# We'll attach the second trapezoid to the right side of the first, flush with its bottom.
# The second trapezoid is larger and less thick, so it will protrude above and below the first.

# Compute translation for alignment:
# Place solid1 at (0,0,0)
# solid1 spans x: 0..base1, y: 0..height1, z: 0..width1
# solid2 spans x: 0..base2, y: 0..height2, z: 0..width2

# For proper alignment, let's attach the left face of solid2 to the right face of solid1
# and align bottom faces in Y, and center solid2 in Z with respect to solid1

# Compute translations:
x_shift = base1  # right face of solid1 to left face of solid2
y_shift = 0     # align bottoms
offset_z = (width1 - width2)/2  # center solid2 in Z with respect to solid1

# Place solid2
solid2_aligned = solid2.translate((x_shift, y_shift, offset_z))

# 6. Union the two solids
total = solid1.union(solid2_aligned)

# 7. Export as STL
total.val().exportStl("MCTS.stl")