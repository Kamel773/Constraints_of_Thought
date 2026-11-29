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

# Helper function to create a right trapezoid profile (lying in X-Y plane)
def make_right_trapezoid(base, top, height):
    # Place base on Y=0 from (-base/2, 0) to (base/2, 0)
    # Place top parallel to base at Y=height, centered
    p1 = (-base/2, 0)
    p2 = (base/2, 0)
    p3 = (top/2, height)
    p4 = (-top/2, height)
    return [p1, p2, p3, p4]

# Create first trapezoidal prism
trapezoid1_pts = make_right_trapezoid(base1, top1, height1)
trapezoid1 = (
    cq.Workplane('XY')
    .polyline(trapezoid1_pts)
    .close()
    .extrude(width1)
)

# Create second trapezoidal prism
trapezoid2_pts = make_right_trapezoid(base2, top2, height2)
trapezoid2 = (
    cq.Workplane('XY')
    .polyline(trapezoid2_pts)
    .close()
    .extrude(width2)
)

# Position the second trapezoid to attach to the right side of the first
# We'll attach it to the face at X = +width1, aligning the bottom bases,
# and rotate so the extrude direction is the same as the width direction of the first prism.

# Step 1: Move second trapezoid so its back is at origin (extrude along +Z by default),
# then rotate about Y so its width extrude aligns with X.
trapezoid2_moved = (
    trapezoid2
    .rotate((0,0,0), (0,1,0), 90)  # Rotate so width is along X
    .translate((width1, 0, 0))      # Move so it sits at the side of the first prism
    # Now we need to align the base faces (in Y-Z plane). The two bases are centered at Z=0, so we may want to center vertically.
    # First trapezoid base ranges from Y=0 to Y=height1, second from Y=0 to Y=height2
    .translate((0, 0, (height1 - height2)/2))  # Center along Z
)

# Combine the two prisms
result = trapezoid1.union(trapezoid2_moved)

# Export to STL
result.val().exportStl("ToT.stl")