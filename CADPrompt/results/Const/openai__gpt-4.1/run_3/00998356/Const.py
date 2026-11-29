import cadquery as cq
import math

# Parameters (from description)
base = 1.19143
height = 0.85714
fillet_inner_radius = 0.094286
fillet_outer_diameter = 0.214604
fillet_outer_radius = fillet_outer_diameter / 2
flat_edge_height = height  # Position from base to flat edge
hole_diameter = 0.094286
extrude_height = 0.085714

# Step 1: Define the triangle points (isosceles, base at y=0)
A = (-base/2, 0)
B = (base/2, 0)
C = (0, height)

# Step 3: Cut the top vertex to make a flat edge
# We'll move the flat edge downward by a small offset to make the flat,
# e.g., flat at y = height - flat_offset
flat_offset = 0.06  # Chosen to make a small flat; adjust as necessary
flat_y = height - flat_offset

# The flat edge is parallel to base, so its endpoints are intersections of y=flat_y with triangle sides
# First, side AC: (A,C)
dx_AC = C[0] - A[0]
dy_AC = C[1] - A[1]
t_AC = (flat_y - A[1]) / dy_AC
flat_left_x = A[0] + dx_AC * t_AC
flat_left = (flat_left_x, flat_y)
# Side BC: (B,C)
dx_BC = C[0] - B[0]
dy_BC = C[1] - B[1]
t_BC = (flat_y - B[1]) / dy_BC
flat_right_x = B[0] + dx_BC * t_BC
flat_right = (flat_right_x, flat_y)

# Step 1: Build the initial profile polyline (A -> flat_left -> flat_right -> B -> A)
triangle_pts = [A, flat_left, flat_right, B, A]  # must close loop explicitly

# Step 2: Create 2D sketch and fillet lower corners
# Correction: To get a face from polyline, use .close().
sk = (
    cq.Workplane('XY')
      .polyline(triangle_pts)
      .close()
      .faces()
      .wires()
      .toPending()
      .face()
      .edges('|Z')  # Only fillet XY-plane edges (the outline)
      .fillet(fillet_inner_radius)
)

# Step 4: Add holes near each corner (slightly offset inwards)
hole_offset = 0.12  # Offset inwards from each corner (adjusted for aesthetics)
# Lower left corner
hole1 = (A[0] + (flat_left[0] - A[0]) * hole_offset / math.hypot(flat_left[0]-A[0], flat_left[1]-A[1]),
         A[1] + (flat_left[1] - A[1]) * hole_offset / math.hypot(flat_left[0]-A[0], flat_left[1]-A[1]))
# Lower right corner
hole2 = (B[0] + (flat_right[0] - B[0]) * hole_offset / math.hypot(flat_right[0]-B[0], flat_right[1]-B[1]),
         B[1] + (flat_right[1] - B[1]) * hole_offset / math.hypot(flat_right[0]-B[0], flat_right[1]-B[1]))
# Top (flat) left
hole3 = (flat_left[0] + (flat_right[0] - flat_left[0]) * 0.5,
          flat_left[1] + (flat_right[1] - flat_left[1]) * 0.5)

# Add holes
sk = (
    sk
    .workplane()
    .pushPoints([hole1, hole2, hole3])
    .hole(hole_diameter)
)

# Step 5: Extrude
part = sk.extrude(extrude_height)

# Step 6: Cut a rectangle from the top flat edge
# Rectangle width is slightly less than the flat edge, height is small
rect_cut_width = abs(flat_right[0] - flat_left[0]) * 0.7
rect_cut_height = extrude_height * 2  # Cut through
rect_cut_center_x = (flat_right[0] + flat_left[0]) / 2
offset_above = 0.02  # How far above flat edge to place the rectangle
part = (
    part
    .faces('>Z')
    .workplane()
    .center(rect_cut_center_x, flat_y + offset_above)
    .rect(rect_cut_width, rect_cut_height)
    .cutBlind(-extrude_height*2)
)

# Step 7: Cut a cylindrical hole near the base center
base_center_x = (A[0] + B[0]) / 2
base_center_y = 0 + hole_offset  # Offset up from base
cyl_hole_diameter = 0.13
part = (
    part
    .faces('>Z')
    .workplane()
    .center(base_center_x, base_center_y)
    .hole(cyl_hole_diameter)
)

# Step 8: Final rotation and translation
# For illustration, rotate 180 deg about X to put base on XY, then center at origin
part = (
    part
    .rotate((0,0,0), (1,0,0), 180)
    .translate((0,0,0))
)

# Export
part.val().exportStl("Const.stl")