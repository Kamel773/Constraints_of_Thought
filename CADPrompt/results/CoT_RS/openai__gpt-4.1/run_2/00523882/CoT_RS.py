import cadquery as cq

# --- Parameters for first trapezoid ---
base1 = 1.11043
top1 = 0.55953
height1 = 0.625913
width1 = 1.0011

# --- Parameters for second trapezoid ---
base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835

# --- Helper function to make a right trapezoid on XY plane ---
def make_right_trapezoid(base, top, height):
    # Right trapezoid with base at y = 0
    pts = [
        (0, 0),              # lower left
        (base, 0),           # lower right
        (top, height),       # upper right
        (0, height)          # upper left
    ]
    return cq.Workplane("XY").polyline(pts).close()

# Create first trapezoidal prism
trapezoid1 = make_right_trapezoid(base1, top1, height1).extrude(width1)

# Create second trapezoidal prism
trapezoid2 = make_right_trapezoid(base2, top2, height2).extrude(width2)

# --- Position and orient the second prism ---
# We want to attach the second (wider, less extruded) to one side of the first
# Let's attach it to the right face (at x = base1)
# The second prism should be aligned so its side rests on the side of the first
# We'll rotate the second prism to match the side slope of the first trapezoid

# Compute the angle of the slanted right edge of the first trapezoid
import math
slope1 = (top1 - base1) / height1  # negative value
angle1 = math.degrees(math.atan2((top1 - base1), height1))  # negative angle

# Move the second prism so its left edge coincides with the right edge of the first trapezoid
# The right edge of the first trapezoid is from (base1, 0) to (top1, height1)
# We'll align the left edge of the second trapezoid (from (0,0) to (0, height2)) to this edge

# Step 1: Rotate the second trapezoid about Z so its edge is parallel to the first's right edge
trapezoid2_rot = trapezoid2.rotate((0,0,0), (0,0,1), angle1)

# Step 2: Translate so its left edge aligns with (base1, 0, 0)
# The left edge of the second trapezoid is at x=0 in its local coordinate system
# We'll align (0,0,0) of trapezoid2_rot to (base1, 0, 0) of trapezoid1
trapezoid2_aligned = trapezoid2_rot.translate((base1, 0, 0))

# Step 3: Since the extrusions differ, align them along the Z (width) axis
# We'll put both prisms at the same z=0
# Optionally, the second prism could be centered on z axis, but here we align the "bottom" faces.

# Combine both prisms
result = trapezoid1.union(trapezoid2_aligned)

# Export as STL
result.val().exportStl("CoT_RS.stl")