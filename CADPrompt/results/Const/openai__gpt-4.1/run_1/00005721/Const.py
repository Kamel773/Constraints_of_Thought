import cadquery as cq
import math

# Step 1: Define side lengths
base_length = 1.5          # The longest side (base), units
height = 0.73113           # Height from base to apex, units
extrude_depth = 0.00472    # Extrusion depth, units

# Step 2: Calculate triangle vertices
# We'll construct an obtuse scalene triangle with base along X axis, centroid at origin, obtuse angle at apex facing +Y
# Place base vertices at ( 0, 0 ) and ( base_length, 0 )
# The apex (third vertex) is above the base, at (apex_x, height)
v1 = (0, 0)
v2 = (base_length, 0)
apex_x = base_length * 0.75
v3 = (apex_x, height)

# Compute centroid
centroid_x = (v1[0] + v2[0] + v3[0]) / 3
centroid_y = (v1[1] + v2[1] + v3[1]) / 3

# Shift vertices so centroid at (0,0)
v1c = (v1[0] - centroid_x, v1[1] - centroid_y)
v2c = (v2[0] - centroid_x, v2[1] - centroid_y)
v3c = (v3[0] - centroid_x, v3[1] - centroid_y)

# Step 3: Create planar face from vertices
triangle_pts = [v1c, v2c, v3c, v1c]  # Ensure closed loop by repeating first point
tri_face = cq.Workplane("XY").polyline(triangle_pts).close().faces().first()

# Step 4: Extrude symmetrically about XY to target depth
# Extrude half depth in both directions
solid = tri_face.workplane(offset=-extrude_depth / 2).extrude(extrude_depth)

# Export
solid.val().exportStl("Const.stl")