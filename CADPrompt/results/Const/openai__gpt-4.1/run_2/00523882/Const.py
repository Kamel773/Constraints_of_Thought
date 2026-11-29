import cadquery as cq

# Parameters for first trapezoidal prism
base1 = 1.11043
top1 = 0.55953
height1 = 0.625913
width1 = 1.0011

# Parameters for second trapezoidal prism
base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835

# Helper: create a right trapezoid profile with base at y=0, top at y=height
# Both bases centered on x=0
def make_right_trapezoid(base, top, height):
    dx = (base - top) / 2.0
    pts = [
        (-base/2, 0),    # left base
        (base/2, 0),     # right base
        (top/2, height), # right top
        (-top/2, height) # left top
    ]
    return pts

# 1. First trapezoid profile
trapezoid1_pts = make_right_trapezoid(base1, top1, height1)
profile1 = cq.Workplane("XY").polyline(trapezoid1_pts).close()
# 2. Extrude first prism
prism1 = profile1.extrude(width1)

# 3. Second trapezoid profile
trapezoid2_pts = make_right_trapezoid(base2, top2, height2)
profile2 = cq.Workplane("XY").polyline(trapezoid2_pts).close()
# 4. Extrude second prism
prism2 = profile2.extrude(width2)

# 5-7. Attach second prism to the left side face of the first prism
# We'll attach along the Y axis (the width direction), with prisms extruded in +Z
# Place prism2 so its right face at Y=0 lines up with the left face of prism1 at Y=0

# The left face of prism1 is at Y=0 (extrude from Y=0 to Y=width1)
# The right face of prism2 is at Y=width2 (extrude from Y=0 to Y=width2)

# So, move prism2 so its Y=width2 face is at Y=0, i.e., translate by -width2 in Y
prism2_aligned = prism2.translate((0, -width2, 0))

# Combine the two solids
assembly = prism1.union(prism2_aligned)

# Export
assembly.val().exportStl("Const.stl")