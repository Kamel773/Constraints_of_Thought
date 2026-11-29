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

# Helper function to create a right trapezoid profile
# (base at y=0, top at y=height, both centered at x=0)
def right_trapezoid(base, top, height):
    dx = (base - top) / 2.0
    pts = [
        (-base/2, 0),
        ( base/2, 0),
        ( top/2, height),
        (-top/2, height),
        (-base/2, 0)
    ]
    return cq.Workplane("XY").polyline(pts).close()

# Create first trapezoidal prism
trapezoid1 = right_trapezoid(base1, top1, height1).extrude(width1)

# Create second trapezoidal prism
trapezoid2_profile = right_trapezoid(base2, top2, height2)
trapezoid2 = trapezoid2_profile.extrude(width2)

# Position the second prism on the right face of the first prism
# The second prism is wider (taller in Y) and less extruded (thinner in Z).
# We will attach the second prism to the right (+X) face of the first trapezoid.

# The right face of the first trapezoid is at x = width1
attach_x = width1
# To align both at their bottom (y=0), but center the second in Z, shift Z by (width1-width2)/2
z_shift = (width1 - width2) / 2
# We want the left face of the second prism to touch the right face of the first prism, so move in X by width1
# The second prism will be rotated 90 degrees about Y to align its extrusion with the X axis

trapezoid2_aligned = (
    trapezoid2
    .rotate((0,0,0), (0,1,0), 90)
    .translate((attach_x, 0, z_shift))
)

# Combine the two prisms
result = trapezoid1.union(trapezoid2_aligned)

# Export as STL
result.val().exportStl("CoT.stl")
