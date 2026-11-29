import cadquery as cq
import math

# Parameters
side_length = 0.929516
extrude_height = 0.3
semicircle_diameter = 0.619677
semicircle_radius = semicircle_diameter / 2

# --- Step 1: Construct equilateral triangle, pointing down ---
# Place base on X axis, pointing down, centered at origin
h = (math.sqrt(3)/2) * side_length
# Base vertices
A = (-side_length/2, h/3)
B = (side_length/2, h/3)
# Bottom vertex (pointing down)
C = (0, -2*h/3)

# --- Step 2: Locate bottom vertex for semicircular cutout ---
semicircle_center = C

# --- Step 3: Build semicircle points (flat edge at bottom) ---
num_arc_points = 64
arc_points = []
for i in range(num_arc_points + 1):
    theta = math.pi * (i / num_arc_points)  # theta in [0, pi]
    x = semicircle_center[0] + semicircle_radius * math.cos(theta)
    y = semicircle_center[1] + semicircle_radius * math.sin(theta)
    arc_points.append((x, y))
# Flat edge (from left to right)
flat_left = (
    semicircle_center[0] - semicircle_radius,
    semicircle_center[1]
)
flat_right = (
    semicircle_center[0] + semicircle_radius,
    semicircle_center[1]
)
semicircle_points = [flat_left] + arc_points + [flat_right]

# --- Step 4: Create solids ---
# Triangle solid
triangle_solid = (
    cq.Workplane("XY")
    .polyline([A, B, C])
    .close()
    .extrude(extrude_height)
)
# Semicircular prism for cutting
semicircle_profile = cq.Workplane("XY").polyline(semicircle_points).close()
semicircle_prism = semicircle_profile.extrude(extrude_height)

# Subtract semicircular prism from triangle solid
final_solid = triangle_solid.cut(semicircle_prism)

# Export STL
final_solid.val().exportStl("Const.stl")