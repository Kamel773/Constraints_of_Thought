import cadquery as cq

# Step 1: Define parameters for the outer trapezoid
length = 0.75
width = 0.340821
left_margin = 0.117823
right_margin = 0.16366
extrusion_height = 0.031444

# Compute corners for the outer trapezoid, centered at origin (XY plane)
# The trapezoid is oriented so that the longer base is at the bottom (Y = -width/2)
# and the shorter base is at the top (Y = +width/2)

outer_bottom_y = -width / 2
outer_top_y = width / 2
outer_bottom_left_x = -length / 2 + left_margin
outer_bottom_right_x = length / 2 - right_margin
outer_top_left_x = -length / 2
outer_top_right_x = length / 2

outer_pts = [
    (outer_bottom_left_x, outer_bottom_y),   # Bottom left
    (outer_bottom_right_x, outer_bottom_y),  # Bottom right
    (outer_top_right_x, outer_top_y),        # Top right
    (outer_top_left_x, outer_top_y)          # Top left
]

# Step 2: Extrude the outer trapezoid
result = (
    cq.Workplane("XY")
    .polyline(outer_pts)
    .close()
    .extrude(extrusion_height)
)

# Step 3: Parameters and points for the inner (hole) trapezoid
hole_offset = 0.047166
inner_length = length - 2 * hole_offset
inner_width = width - 2 * hole_offset
inner_left_margin = left_margin + hole_offset
inner_right_margin = right_margin + hole_offset

inner_bottom_y = -inner_width / 2
inner_top_y = inner_width / 2
inner_bottom_left_x = -inner_length / 2 + inner_left_margin
inner_bottom_right_x = inner_length / 2 - inner_right_margin
inner_top_left_x = -inner_length / 2
inner_top_right_x = inner_length / 2

inner_pts = [
    (inner_bottom_left_x, inner_bottom_y),   # Bottom left
    (inner_bottom_right_x, inner_bottom_y),  # Bottom right
    (inner_top_right_x, inner_top_y),        # Top right
    (inner_top_left_x, inner_top_y)          # Top left
]

# Step 4: Align the inner trapezoid concentrically (since all centerings are symmetric, this is automatic)

# Step 5: Cut the through trapezoidal hole
result = (
    result.faces('>Z').workplane()
    .polyline(inner_pts)
    .close()
    .cutBlind(-extrusion_height)
)

# Export as STL
result.val().exportStl("Const.stl")