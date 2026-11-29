import cadquery as cq
import math

# Parameters
main_diameter = 1.5
main_radius = main_diameter / 2
main_height = 0.1
hole_diameter = 0.1124
hole_radius = hole_diameter / 2
padding = 0.041187

# Calculate offset for hole centers
hole_offset = (main_radius - hole_radius - padding)

# Square pattern before rotation (positions relative to center)
hole_positions = [
    ( hole_offset,  hole_offset),
    ( hole_offset, -hole_offset),
    (-hole_offset,  hole_offset),
    (-hole_offset, -hole_offset)
]

# Rotate square pattern by 45 degrees
angle_rad = math.radians(45)
cos_a = math.cos(angle_rad)
sin_a = math.sin(angle_rad)
def rotate_point(x, y, angle_rad):
    xr = x * cos_a - y * sin_a
    yr = x * sin_a + y * cos_a
    return (xr, yr)
hole_positions_rotated = [rotate_point(x, y, angle_rad) for x, y in hole_positions]

# Create the main cylinder
result = cq.Workplane("XY").circle(main_radius).extrude(main_height)

# Cut the four holes
for x, y in hole_positions_rotated:
    result = result.faces(">Z").workplane().center(x, y).hole(hole_diameter, main_height)

# Rotate the part 90 deg around Y to stand it up, then move to center in 3D space
# After rotation, cylinder axis is along X, so center in X; main cylinder is from 0 to +main_height along Z, so center in Z
result = result.rotate((0,0,0), (0,1,0), 90)
# After rotation, the bounding box extends from 0 to main_height in X; to center, translate by -main_height/2 in X
offset_x = -main_height / 2
# The cylinder is centered at (0,0) in Y,Z, so no need to move
result = result.translate((offset_x, 0, 0))

result.val().exportStl("MCTS_with_CoT.stl")