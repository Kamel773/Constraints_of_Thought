import cadquery as cq

# Parameters
rect_length = 0.477273
rect_height = 0.2727275
tri_base = 0.204545
prism_width = 0.75

# Rectangle base points (centered at origin)
left_x = -rect_length/2
right_x = rect_length/2
bottom_y = 0
rect_top_y = rect_height

# Triangle base points (centered on rectangle)
tri_base_left_x = -tri_base/2
tri_base_right_x = tri_base/2
tri_base_y = rect_top_y

# The triangle's apex (above the top edge, vertical, to form a pentagon)
# For a true pentagon, the apex's y can be computed so the two upper sides are equal
# We'll set the apex x = 0, and calculate its y so that the triangle's sides are equal to the base's corners
# Let h be the vertical distance from tri_base_y to apex_y
# Use isosceles triangle formula: side_length^2 = (tri_base/2)^2 + h^2
# To make the pentagon look balanced, let's set the height of the triangle to 0.25*rect_length
tri_height = 0.25 * rect_length
apex_x = 0
apex_y = tri_base_y + tri_height

# List 2D points in order: bottom left, bottom right, top right, triangle base right, apex, triangle base left, top left
points = [
    (left_x, bottom_y),
    (right_x, bottom_y),
    (right_x, rect_top_y),
    (tri_base_right_x, tri_base_y),
    (apex_x, apex_y),
    (tri_base_left_x, tri_base_y),
    (left_x, rect_top_y)
]

result = cq.Workplane("XY").polyline(points).close().extrude(prism_width)

# Optional fillet for smoother transition between rectangle and triangle (vertical edges)
# Let's select the two vertical edges at x = tri_base/2 and x = -tri_base/2, from the rectangle top to triangle base right/left
# For simplicity, fillet all vertical edges with a small radius if desired
# result = result.edges("|Z").fillet(0.01)

result.val().exportStl("MCTS_with_CoT.stl")