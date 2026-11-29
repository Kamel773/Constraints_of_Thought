import cadquery as cq

# --- Step 1: Define the base face of the first right trapezoidal prism ---
# Parameters for trapezoid 1
base1 = 1.11043
top1 = 0.55953
height1 = 0.625913
width1 = 1.0011

# Create 2D points for the trapezoid profile (centered at origin for easy extrusion)
# We'll lay the base at y = -height1/2, and the top at y = +height1/2
x0 = -base1/2
x1 = base1/2
x2 = top1/2
x3 = -top1/2
yb = -height1/2
yt = height1/2
trapezoid1_profile = [
    (x0, yb),  # Bottom left
    (x1, yb),  # Bottom right
    (x2, yt),  # Top right
    (x3, yt),  # Top left
]

# --- Step 2: Extrude the first trapezoid ---
w1 = width1
# Extrude in the X direction (width axis), so we draw in the YZ plane and extrude along X
trapezoid1 = (
    cq.Workplane("YZ")
    .polyline(trapezoid1_profile)
    .close()
    .extrude(w1, both=True)  # Centered on origin
)

# --- Step 3: Define the base face of the second right trapezoidal prism ---
base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835

x0_2 = -base2/2
x1_2 = base2/2
x2_2 = top2/2
x3_2 = -top2/2
yb_2 = -height2/2
yt_2 = height2/2
trapezoid2_profile = [
    (x0_2, yb_2),
    (x1_2, yb_2),
    (x2_2, yt_2),
    (x3_2, yt_2),
]

# --- Step 4: Extrude the second trapezoid ---
w2 = width2
trapezoid2 = (
    cq.Workplane("YZ")
    .polyline(trapezoid2_profile)
    .close()
    .extrude(w2, both=True)
)

# --- Step 5-7: Align and attach the second prism to the right side (positive X) of the first ---
# Since both prisms are extruded symmetrically along X (width), their centers are at X=0.
# The right face of prism 1 is at +w1/2, and the left face of prism 2 is at -w2/2.
# To bring the left face of trapezoid2 to the right face of trapezoid1, translate by (w1/2 + w2/2) along X.
# Since both are extruded along X and drawn in the same YZ plane, base and height faces are aligned and parallel.
attach_dx = (w1/2) + (w2/2)
trapezoid2_aligned = trapezoid2.translate((attach_dx, 0, 0))

# --- Step 8: Combine both solids ---
assembly = trapezoid1.union(trapezoid2_aligned)

# --- Export ---
assembly.val().exportStl("Const.stl")