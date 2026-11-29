import cadquery as cq
import math

# First rectangle base
length1 = 1.40217
width1 = 0.062517
height1 = 0.75

# Second rectangle (top)
length2 = 1.27174
width2 = 0.103421
height2 = 0.75

# Trapezoid parameters
trapezoid_base = 1.33696  # bottom width
trapezoid_top = 1.28      # slightly smaller than base
trapezoid_height = 0.75
trapezoid_depth = 0.11     # slightly longer than width2 (0.103421)
trapezoid_angle_deg = 72

# 1. Sketch and extrude base rectangle
result = (
    cq.Workplane("XY")
    .rect(length1, width1)
    .extrude(height1)
)

# 2. Sketch and extrude second rectangle on top, centered
# Offset in X and Y to center the second rectangle on the first
rect2_x = (length1 - length2) / 2
rect2_y = (width1 - width2) / 2
result = (
    result
    .faces(">Z").workplane(centerOption="CenterOfMass")
    .rect(length2, width2)
    .extrude(height2)
)

# 3. Sketch and extrude isosceles trapezoid on top of the second rectangle
# The trapezoid will be centered on top, its depth slightly larger than width2
# It sits on the top face of the second rectangle
trapezoid_y = 0  # Centered
# Vertices for the trapezoid (in local coordinates, centered at origin)
hb = trapezoid_base / 2
ht = trapezoid_top / 2
dh = trapezoid_height
half_depth = trapezoid_depth / 2
trapezoid_pts = [
    (-hb, -half_depth),   # bottom left
    (hb, -half_depth),    # bottom right
    (ht, half_depth),     # top right
    (-ht, half_depth)     # top left
]
# Extrude in Z (height)
result = (
    result
    .faces(">Z").workplane(centerOption="CenterOfMass")
    .polyline(trapezoid_pts + [trapezoid_pts[0]])
    .close()
    .extrude(trapezoid_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")