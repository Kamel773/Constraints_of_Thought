import cadquery as cq
# Rectangle dimensions
rect_length = 0.75
rect_width = 0.664347
# Trapezoid dimensions
trap_height = 0.374227
trap_base_short = 0.280836
trap_base_long = 0.562673
extrude_depth = rect_width
# Start sketch on XY
wp = cq.Workplane('XY')
# Draw rectangle centered at origin
wp = wp.rect(rect_length, rect_width)
# Calculate rectangle edge for trapezoid attachment (right side, x=+rect_length/2)
# Place trapezoid so its longer base aligns with the right short edge of the rectangle
# Trapezoid base coordinates (attach at right short edge):
# Rectangle's right edge is at x0 = +rect_length/2
# Rectangle's top and bottom: y0_top = +rect_width/2, y0_bot = -rect_width/2
# Attach trapezoid's longer base (trap_base_long) to rectangle's right short edge, centered vertically
trap_x0 = rect_length / 2
trap_yc = 0  # Centered on rectangle's short edge
trap_y1 = trap_yc + trap_base_long / 2
trap_y2 = trap_yc - trap_base_long / 2
# The other base (shorter one) is displaced by trap_height in +X, centered horizontally
trap_x1 = trap_x0 + trap_height
trap_y3 = trap_yc + trap_base_short / 2
trap_y4 = trap_yc - trap_base_short / 2
# Define the 6-point profile (rectangle CCW from bottom left), then trapezoid CCW
pts = [
    (-rect_length/2, -rect_width/2),
    ( rect_length/2, -rect_width/2),
    ( rect_length/2,  rect_width/2),
    (-rect_length/2,  rect_width/2),
    (-rect_length/2, -rect_width/2),
    # Trapezoid points (starting from lower rectangle edge, right side)
]
# Rectangle corners for reference
rect_br = (rect_length/2, -rect_width/2)
rect_tr = (rect_length/2, rect_width/2)
# Trapezoid points in CCW starting at (trap_x0, trap_y2) (bottom), up to (trap_x0, trap_y1) (top), then to (trap_x1, trap_y3), then to (trap_x1, trap_y4)
trap_pts = [
    (trap_x0, trap_y2),
    (trap_x0, trap_y1),
    (trap_x1, trap_y3),
    (trap_x1, trap_y4),
    (trap_x0, trap_y2)
]
# Build the profile: rectangle, then trapezoid starting at bottom right corner
profile = (
    cq.Workplane('XY')
    .polyline([
        (-rect_length/2, -rect_width/2), # bottom left
        ( rect_length/2, -rect_width/2), # bottom right
        ( rect_length/2,  rect_width/2), # top right
        (-rect_length/2,  rect_width/2), # top left
        (-rect_length/2, -rect_width/2), # close rectangle
    ])
    # Move to bottom right corner
    .moveTo(rect_br[0], rect_br[1])
    .lineTo(trap_x0, trap_y2) # bottom of long base
    .lineTo(trap_x0, trap_y1) # top of long base
    .lineTo(trap_x1, trap_y3) # top of short base
    .lineTo(trap_x1, trap_y4) # bottom of short base
    .close()
)
solid = profile.extrude(extrude_depth)
solid.val().exportStl("MCTS_with_CoT.stl")