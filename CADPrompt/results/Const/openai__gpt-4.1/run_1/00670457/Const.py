import cadquery as cq

# Dimensions
rect_length = 0.051687  # shorter edge
rect_width = 0.120604   # longer edge
extrude_height = 0.75

# Trapezium parameters
trap_base = rect_length  # base attached to rectangle
trap_top = rect_length * 0.6  # arbitrary, shorter than base for isosceles trapezium
trap_height = rect_length * 0.6  # arbitrary trapezium height

# Create the rectangle sketch (lying in XY plane, origin at (0,0))
profile = cq.Workplane("XY") \
    .rect(rect_length, rect_width)

# Coordinates for rectangle: center at (0,0)
# Rectangle bottom edge: y = -rect_width/2, from x = -rect_length/2 to x = +rect_length/2

# Define the trapezium base so it attaches to the bottom edge of the rectangle
# Trapezium base coincides with rectangle's bottom edge
t_base_left = (-rect_length/2, -rect_width/2)
t_base_right = (rect_length/2, -rect_width/2)
# Trapezium top is centered horizontally above the base at a distance trap_height down
t_top_left = (-trap_top/2, -rect_width/2 - trap_height)
t_top_right = (trap_top/2, -rect_width/2 - trap_height)

# Draw the trapezium as a polyline
trapezium_points = [
    t_base_left,
    t_base_right,
    t_top_right,
    t_top_left
]

# Add the trapezium to the profile
profile = profile.polyline(trapezium_points).close()

# Extrude the combined profile
result = profile.extrude(extrude_height)

# Export as STL
result.val().exportStl("Const.stl")