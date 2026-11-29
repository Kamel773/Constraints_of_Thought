import cadquery as cq
import math

# Parameters from the description
bottom_length = 0.628103
bottom_y = 0.0
bottom_center_x = 0.0

height = 0.722001

top_length = 0.240157
top_y = height
top_center_x = 0.009237

extrude_height = 0.011084
translation_x = -0.018474

# Calculate bottom edge endpoints
bottom_left_x = bottom_center_x - bottom_length / 2
bottom_right_x = bottom_center_x + bottom_length / 2
bottom_left = (bottom_left_x, bottom_y)
bottom_right = (bottom_right_x, bottom_y)

# Calculate top edge endpoints
# The top edge is shifted right by 0.009237 from the center of the bottom edge
# So center_x = 0.009237
# The top edge runs from (top_center_x - top_length/2, top_y) to (top_center_x + top_length/2, top_y)
top_left_x = top_center_x - top_length / 2
top_right_x = top_center_x + top_length / 2
top_left = (top_left_x, top_y)
top_right = (top_right_x, top_y)

# For reference: Check isosceles and base angle constraints
# Calculate side vectors
left_vec = (top_left[0] - bottom_left[0], top_left[1] - bottom_left[1])
right_vec = (top_right[0] - bottom_right[0], top_right[1] - bottom_right[1])
# Calculate side lengths
left_len = math.hypot(*left_vec)
right_len = math.hypot(*right_vec)
# Calculate base angles
# angle between bottom edge (to the right) and left_vec
bottom_edge_vec = (bottom_right[0] - bottom_left[0], bottom_right[1] - bottom_left[1])
def angle_between(v1, v2):
    dot = v1[0]*v2[0] + v1[1]*v2[1]
    l1 = math.hypot(*v1)
    l2 = math.hypot(*v2)
    cos_theta = dot / (l1 * l2)
    return math.degrees(math.acos(cos_theta))
left_angle = angle_between(bottom_edge_vec, left_vec)
right_angle = angle_between((-bottom_edge_vec[0], -bottom_edge_vec[1]), (top_right[0] - bottom_right[0], top_right[1] - bottom_right[1]))
# # Uncomment for debugging
# print(f"Left side length: {left_len:.6f}, Right side length: {right_len:.6f}")
# print(f"Base angles: left {left_angle:.2f}°, right {right_angle:.2f}°")

# Create the sketch
trapezium_pts = [
    bottom_left,
    bottom_right,
    top_right,
    top_left
]

result = (
    cq.Workplane("XY")
    .polyline(trapezium_pts)
    .close()
    .extrude(extrude_height)
    .translate((translation_x, 0, 0))
)

# Export STL
result.val().exportStl("Const.stl")