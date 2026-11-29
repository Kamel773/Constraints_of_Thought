import cadquery as cq

# Rectangle dimensions
rect_length = 0.75
rect_width = 0.664347
extrude_depth = 0.664347

# Trapezoid dimensions
trap_height = 0.374227
trap_base1 = 0.280836  # shorter base
trap_base2 = 0.562673  # longer base (to attach to rectangle)

# Start sketch on XY plane
wp = cq.Workplane('XY')

# Draw main rectangle at origin
wp = wp.rect(rect_length, rect_width)

# Find rectangle position for trapezoid placement: attach to right edge (along +X)
# Rectangle center is at (0,0), so right edge x = rect_length/2
trap_attach_x = rect_length / 2
trap_attach_y = 0  # Centered along Y

# Trapezoid points (attach longer base to rectangle right edge)
# Place longer base aligned with rectangle's right edge, centered vertically
# Trapezoid base2 (longer base) aligns from y0 to y1 on right edge
trap_base2_y0 = -trap_base2 / 2
trap_base2_y1 = trap_base2 / 2
# Shorter base (base1) is at the far right, offset by trap_height in X
trap_base1_y0 = -trap_base1 / 2
trap_base1_y1 = trap_base1 / 2

# Points of the trapezoid in (x,y):
# P0: (trap_attach_x, trap_base2_y0)        (start of longer base, attached to rectangle)
# P1: (trap_attach_x, trap_base2_y1)        (end of longer base, attached to rectangle)
# P2: (trap_attach_x + trap_height, trap_base1_y1)  (end of shorter base)
# P3: (trap_attach_x + trap_height, trap_base1_y0)  (start of shorter base)

trapezoid_pts = [
    (trap_attach_x, trap_base2_y0),
    (trap_attach_x, trap_base2_y1),
    (trap_attach_x + trap_height, trap_base1_y1),
    (trap_attach_x + trap_height, trap_base1_y0)
]

# Combine rectangle and trapezoid sketches
profile = (
    cq.Workplane('XY')
    .rect(rect_length, rect_width)
    .polyline(trapezoid_pts).close()
)

# Extrude the combined profile
result = profile.extrude(extrude_depth)

# Export as STL
result.val().exportStl("MCTS_with_CoT.stl")