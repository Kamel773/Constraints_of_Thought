import cadquery as cq

# Parameters
length = 0.75  # rectangle length
width = 0.042  # rectangle width
height = 0.0018  # rectangle height (thin dimension)
sq1_side = 0.021  # first square side (on rectangle)
sq2_side = 0.0192  # second square side (above first)
depth = 0.84  # extrusion depth

# Compute key points
# Base rectangle: bottom left at (0, 0), top right at (length, height)
# The rectangle spans from x=0 to x=length, y=0 to y=height
# The centerline x position:
center_x = length / 2

# First Square (sq1):
# Bottom right corner aligns with rectangle's top right (length, height)
# Bottom left aligns with rectangle's vertical centerline (center_x, height)
# So, bottom left: (center_x, height)
# Bottom right: (length, height)
# Top right: (length, height + sq1_side)
# Top left: (center_x, height + sq1_side)

# Second Square (sq2):
# Bottom right aligns with top right of first square (length, height + sq1_side)
# So, bottom right: (length, height + sq1_side)
# Bottom left: (length - sq2_side, height + sq1_side)
# Top right: (length, height + sq1_side + sq2_side)
# Top left: (length - sq2_side, height + sq1_side + sq2_side)

# Build the closed profile by walking around the perimeter
pts = [
    (0, 0),  # rect bottom left
    (length, 0),  # rect bottom right
    (length, height),  # rect top right
    (center_x, height),  # first square bottom left
    (center_x, height + sq1_side),  # first square top left
    (length, height + sq1_side),  # first square top right / sq2 bottom right
    (length - sq2_side, height + sq1_side),  # sq2 bottom left
    (length - sq2_side, height + sq1_side + sq2_side),  # sq2 top left
    (length, height + sq1_side + sq2_side),  # sq2 top right
    (length, height + sq1_side),  # close sq2 to sq1 top right
    (center_x, height + sq1_side),  # back to sq1 top left
    (center_x, height),  # back to sq1 bottom left
    (0, height),  # rect top left
    (0, 0)  # back to start to close
]

# Clean up: Remove repeated points for a clean wire
profile_pts = [pts[0], pts[1], pts[2], pts[3], pts[4], pts[5], pts[6], pts[7], pts[8], pts[12], pts[13]]

# Build the sketch
wp = cq.Workplane("XY")
wp = wp.polyline(profile_pts).close()

# Extrude
result = wp.extrude(depth)

# Export to STL
result.val().exportStl("MCTS_with_Const.stl")