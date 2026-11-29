import cadquery as cq

# Dimensions
rect_length = 0.051687  # shorter edge
rect_width = 0.120604   # longer edge
extrude_height = 0.75

# Trapezium dimensions
trap_base = rect_length
trap_top = rect_length / 2   # Arbitrary choice: make the top half the base
trap_height = rect_length    # Arbitrary: use base length as height

# Start new workplane
wp = cq.Workplane("XY")

# Define rectangle corners (centered at origin)
rect_pts = [
    (-rect_length/2, -rect_width/2),
    (rect_length/2, -rect_width/2),
    (rect_length/2, rect_width/2),
    (-rect_length/2, rect_width/2)
]

# Draw rectangle
wp = wp.polyline(rect_pts).close()

# Define trapezium points
# Attach base of trapezium to the rectangle's top edge (y=+rect_width/2)
# Place the trapezium symmetrically about x=0
trap_base_y = rect_width/2
trap_top_y = trap_base_y + trap_height
trap_pts = [
    (-trap_base/2, trap_base_y),     # left base
    (trap_base/2, trap_base_y),      # right base
    (trap_top/2, trap_top_y),        # right top
    (-trap_top/2, trap_top_y)        # left top
]

# Draw trapezium
wp = wp.polyline(trap_pts).close()

# The two profiles are now joined into one closed profile (as they share the top rectangle edge)

# Extrude
solid = wp.extrude(extrude_height)

# Export
solid.val().exportStl("MCTS.stl")