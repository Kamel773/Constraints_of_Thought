import cadquery as cq

base1 = 1.11043
top1 = 0.55953
height1 = 0.625913
width1 = 1.0011

base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835

def make_right_trapezoid(wp, base_length, top_length, height):
    shift = base_length - top_length
    pts = [
        (0, 0),
        (base_length, 0),
        (base_length, height),
        (shift, height),
        (0, 0)
    ]
    return wp.polyline(pts).close()

# First right trapezoidal prism
wp1 = cq.Workplane("XY")
wp1 = make_right_trapezoid(wp1, base1, top1, height1)
prism1 = wp1.extrude(width1)

# Second right trapezoidal prism
wp2 = cq.Workplane("XY")
wp2 = make_right_trapezoid(wp2, base2, top2, height2)
prism2 = wp2.extrude(width2)

# Attach the second prism to the right face of the first prism, aligning the bottom edges
# The right face of prism1 lies at x = base1, and its width is along +Z.
# We want prism2 to be flush against the right face of prism1, likely with its XY face aligned.
# We also want the bases to be coplanar at y=0, and the second prism to be centered vertically
# Assume no additional rotation is necessary unless otherwise specified.

# Since prism2 is less extruded (width2 << width1), let's attach it such that its Z=0 face is coplanar with Z=width1 (the far side of prism1), i.e., attach onto the right face of prism1
# So, translate prism2 in X by base1 (to the right edge of prism1), and in Z by width1 - width2/2 (to be flush with the right face)
# But since extrude always goes in +Z, flush means translating Z by width1 - width2
prism2_aligned = prism2.translate((base1, 0, width1 - width2))

result = prism1.union(prism2_aligned)

result.val().exportStl("MCTS_with_Const.stl")
