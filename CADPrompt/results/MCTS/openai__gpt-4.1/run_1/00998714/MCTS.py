import cadquery as cq
import math

# Triangle side length
side = 0.929516
# Semicircle diameter
semicircle_d = 0.619677
semicircle_r = semicircle_d / 2
# Extrude height
height = 0.3

# Calculate height of the equilateral triangle
triangle_h = (math.sqrt(3) / 2) * side

# Vertices of the triangle, point downward, centered at origin
# Bottom vertex at (0, -triangle_h/3)
# Top left and right at (-side/2, +2*triangle_h/3) and (+side/2, +2*triangle_h/3)
A = (0, -triangle_h/3)  # Bottom vertex (where the semicircle will be cut)
B = (-side/2, 2*triangle_h/3)
C = (side/2, 2*triangle_h/3)

# Make the triangle sketch
triangle = (
    cq.Workplane("XY")
    .polyline([A, B, C, A])
    .close()
)

# Semicircular notch: center at bottom vertex A, arc faces outward (down)
# To cut properly, draw the semicircle below A, i.e., center at (0, -triangle_h/3 - semicircle_r)
semicircle_center = (0, -triangle_h/3 - semicircle_r)

# Sketch the semicircle and extrude it a bit to use as a cut tool
semicircle = (
    cq.Workplane("XY")
    .center(semicircle_center[0], semicircle_center[1])
    .circle(semicircle_r)
    .extrude(height*2)  # Extrude through the triangle
)

# Cut the lower half only: position the extrude so it only removes the desired semicircle
# We'll use the triangle sketch, extrude it, then cut the semicircle
solid = (
    triangle
    .extrude(height)
    .cut(semicircle)
)

# Save as STL
solid.val().exportStl("MCTS.stl")