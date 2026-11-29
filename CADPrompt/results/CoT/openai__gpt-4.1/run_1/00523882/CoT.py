import cadquery as cq

# First trapezoidal prism parameters
base1 = 1.11043
top1 = 0.55953
height1 = 0.625913
width1 = 1.0011

# Second trapezoidal prism parameters
base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835

# Helper to make a right trapezoid as a wire (shorter top shifted to one side)
def make_right_trapezoid(base, top, height):
    # Place base along X, origin at (0,0)
    # Right side is vertical
    # Top is parallel to base, offset by (base - top) on the left
    pts = [
        (0, 0),              # bottom left
        (base, 0),           # bottom right
        (base, height),      # top right
        (base - top, height),# top left
        (0, 0)
    ]
    return cq.Workplane("XY").polyline(pts).close()

# Make the first trapezoidal prism
trapezoid1 = make_right_trapezoid(base1, top1, height1).extrude(width1)

# Make the second, larger trapezoidal prism
trapezoid2_profile = make_right_trapezoid(base2, top2, height2)
trapezoid2 = trapezoid2_profile.extrude(width2)

# Now, position the second prism so it attaches to the right side of the first prism
# The right side of the first prism is at x=base1, spanning y=0 to y=height1
# The width direction is Z; so the right face is at x=base1

# To align: rotate the second prism so its base is vertical (rotate -90deg about Z),
# and move it so its left face aligns with the right face of the first prism.

# First, rotate the second trapezoid so its extrusion is along X (matching the width of the first)
trapezoid2 = trapezoid2.rotate((0,0,0), (0,0,1), -90)

# Next, translate it to align:
# width2 now extends along X, so its left face is at x=0, right face at x=width2
# We want its left face at x=base1
# Also, align its bottom with the bottom of the first prism (y=0), and center it in Z to match the center of the first prism (first prism extends z=0 to z=width1)
# So offset in X by base1, Y by 0, Z by (width1-width2)/2
trapezoid2 = trapezoid2.translate((base1, 0, (width1-width2)/2))

# Combine the two solids
assembly = trapezoid1.union(trapezoid2)

# Export to STL
assembly.val().exportStl("CoT.stl")
