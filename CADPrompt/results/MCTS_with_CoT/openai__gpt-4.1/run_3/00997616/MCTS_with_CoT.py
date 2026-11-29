import cadquery as cq

# Dimensions
rect_width = 1.30586
rect_height = 0.616516
triangle_total_height = 1.25576
extrude_height = 0.023051
bottom_triangle_base = 0.019678
bottom_triangle_height = 0.101205

# Calculate triangle (on top) height
triangle_height = triangle_total_height - rect_height

# Rectangle base: centered at (0,0)
rect_x0 = -rect_width/2
rect_y0 = -rect_height/2
rect_x1 = rect_width/2
rect_y1 = rect_height/2

# Top triangle apex
triangle_apex_x = 0
triangle_apex_y = rect_y1 + triangle_height

# Bottom-left cut triangle
bl_cut_base_x = rect_x0
bl_cut_base_y = rect_y0
bl_cut_tip_x = rect_x0 + bottom_triangle_base
bl_cut_tip_y = rect_y0 + bottom_triangle_height

# Bottom-right cut triangle
br_cut_base_x = rect_x1
br_cut_base_y = rect_y0
br_cut_tip_x = rect_x1 - bottom_triangle_base
br_cut_tip_y = rect_y0 + bottom_triangle_height

# Build pentagon profile
pentagon_pts = [
    (rect_x0, rect_y0),  # Bottom-left (before cut)
    (rect_x1, rect_y0),  # Bottom-right (before cut)
    (rect_x1, rect_y1),  # Top-right
    (triangle_apex_x, triangle_apex_y),  # Top apex
    (rect_x0, rect_y1)   # Top-left
]

# Start sketch
wp = cq.Workplane("XY")
profile = (
    wp.polyline([
        # Start at bottom-left after cut
        (bl_cut_tip_x, bl_cut_tip_y),
        (rect_x0, rect_y1),
        (triangle_apex_x, triangle_apex_y),
        (rect_x1, rect_y1),
        (br_cut_tip_x, br_cut_tip_y),
        (rect_x1, rect_y0),
        (br_cut_tip_x, br_cut_tip_y),  # Trace cut triangle hypotenuse back
        (bl_cut_tip_x, bl_cut_tip_y)
    ]).close()
)

# Extrude
solid = profile.extrude(extrude_height)

# Rotate -90 deg about Z axis
solid = solid.rotate((0, 0, 0), (0, 0, 1), -90)
# Translate to center at (0.605354, -0.75, 0)
solid = solid.translate((0.605354, -0.75, 0))

solid.val().exportStl("MCTS_with_CoT.stl")