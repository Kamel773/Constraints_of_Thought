import cadquery as cq

# Dimensions for the outer trapezoid
length = 0.75  # along X
width = 0.340821  # along Y
height = 0.031444  # extrusion height
right_margin = 0.16366  # right (top) base margin
left_margin = 0.117823  # left (bottom) base margin

top_base = width - 2 * right_margin  # top base length (Y)
bottom_base = width - 2 * left_margin  # bottom base length (Y)

# The outer trapezoid vertices (in the XY plane, centered at origin)
half_length = length / 2
outer_pts = [
    (-half_length, -bottom_base / 2),  # bottom left
    (-half_length,  bottom_base / 2),  # bottom right
    ( half_length,  top_base / 2),     # top right
    ( half_length, -top_base / 2)      # top left
]

# Create the outer trapezoid wire and extrude
outer_trapezoid = (
    cq.Workplane("XY")
    .polyline(outer_pts)
    .close()
    .extrude(height)
)

# Inner (hole) offset
offset = 0.047166

# Calculate inner trapezoid bases and margins
inner_length = length - 2 * offset
inner_top_base = top_base - 2 * offset
inner_bottom_base = bottom_base - 2 * offset

# The inner trapezoid vertices (in the XY plane, centered at origin)
inner_half_length = inner_length / 2
inner_pts = [
    (-inner_half_length, -inner_bottom_base / 2),
    (-inner_half_length,  inner_bottom_base / 2),
    ( inner_half_length,  inner_top_base / 2),
    ( inner_half_length, -inner_top_base / 2)
]

# Create the inner trapezoid wire
inner_trapezoid = (
    cq.Workplane("XY")
    .polyline(inner_pts)
    .close()
)

# Cut the inner trapezoid through the solid to make the hole
final = outer_trapezoid.cut(inner_trapezoid.extrude(height + 1e-3))  # extrude just a bit more to ensure through cut

# Export as STL
final.val().exportStl("CoT_RS.stl")
