import cadquery as cq

# Rectangle dimensions
rect_length = 0.051687  # shorter edge (X axis)
rect_width = 0.120604   # longer edge (Y axis)
extrude_height = 0.75

# Trapezium dimensions
trap_base = rect_length  # base aligns to rectangle's short edge
trap_top = 0.03          # arbitrary value >0 for the top, less than base for isosceles trapezium
trap_height = 0.03       # height of trapezium

# Start a sketch on the XY plane
wp = cq.Workplane("XY")

# Draw rectangle (centered at origin)
rect = wp.rect(rect_length, rect_width)

# Position the trapezium so that its base aligns with the top short edge of the rectangle
# Rectangle corners (centered):
# Lower left:  (-rect_length/2, -rect_width/2)
# Upper left:  (-rect_length/2,  rect_width/2)
# Upper right: ( rect_length/2,  rect_width/2)
# Lower right: ( rect_length/2, -rect_width/2)

# Trapezium base coincides with Y = +rect_width/2
trap_base_y = rect_width/2
trap_top_y = trap_base_y + trap_height
trap_left_x = -trap_base/2
trap_right_x = trap_base/2
trap_top_left_x = -trap_top/2
trap_top_right_x = trap_top/2

# Define the points of the trapezium (base to top, counterclockwise):
trapezium_pts = [
    (trap_left_x, trap_base_y),
    (trap_right_x, trap_base_y),
    (trap_top_right_x, trap_top_y),
    (trap_top_left_x, trap_top_y)
]

# Make the combined profile
profile = (
    wp.rect(rect_length, rect_width)
      .moveTo(trapezium_pts[0][0], trapezium_pts[0][1])
      .polyline(trapezium_pts[1:]+[trapezium_pts[0]])
)

# Extrude the combined profile
result = profile.close().extrude(extrude_height)

# Export as STL
result.val().exportStl("MCTS_with_CoT.stl")