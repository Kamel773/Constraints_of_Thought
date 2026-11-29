import cadquery as cq

# Main trapezoid dimensions
length = 0.75  # bottom width (long base)
height = 0.340821  # vertical height
extrude_height = 0.031444  # extrusion height
left_margin = 0.117823
right_margin = 0.16366

# Compute top width
top_width = length - left_margin - right_margin

offset = 0.047166  # amount to offset each edge inward for the hole

# Trapezoid points (centered at (0, 0))
y_bottom = -height / 2
x_left_bottom = -length / 2
x_right_bottom = length / 2

y_top = height / 2
x_left_top = -top_width / 2
x_right_top = top_width / 2

base_trapezoid_pts = [
    (x_left_bottom, y_bottom),
    (x_right_bottom, y_bottom),
    (x_right_top, y_top),
    (x_left_top, y_top)
]

# Create the base solid
result = (
    cq.Workplane("XY")
    .polyline(base_trapezoid_pts)
    .close()
    .extrude(extrude_height)
)

# Create the inner offset profile as a Wire, then extract its vertices as tuples
inner_profile_wire = (
    cq.Workplane("XY")
    .polyline(base_trapezoid_pts)
    .close()
    .offset2D(-offset)
    .val()
)
inner_profile_pts = [(v.X, v.Y) for v in inner_profile_wire.Vertices()]

# Remove the inner trapezoidal prism (cut the hole)
result = result.cut(
    cq.Workplane("XY")
      .polyline(inner_profile_pts)
      .close()
      .extrude(extrude_height + 1e-4)
)

# Export the model to STL
result.val().exportStl("MCTS.stl")