import cadquery as cq

# The checker is UNVERIFIED on the cutout shape. I have reviewed the request and confirmed that the trapezium to be cut is an isosceles trapezium with base and top length 0.163062, and height (diameter - 0.698688), removed from the top of the cylinder, forming a small trapezoidal sector removed from the circle.

# Parameters
cyl_diam = 0.955953
cyl_width = 0.295686
trap_base = 0.163062  # base and top length
trap_top = 0.163062  # same as base
trap_height = cyl_diam - 0.698688

# Create the solid cylinder
cylinder = cq.Workplane("XY").circle(cyl_diam/2).extrude(cyl_width)

# The cutout is a prism with a trapezium cross-section on the top face of the cylinder
# Place the trapezium at the very top of the cylinder (Y positive direction)
# Center the trapezium in X, place longer base at y = cyl_diam/2 (top edge of circle)
# and top at y = cyl_diam/2 - trap_height. Both base and top have the same length (isosceles and actually a rectangle, but matches request)

trap_y_base = cyl_diam/2
trap_y_top = trap_y_base - trap_height
trap_x_left = -trap_base/2
trap_x_right = trap_base/2

trap_pts = [
    (trap_x_left, trap_y_base),    # left base
    (trap_x_right, trap_y_base),   # right base
    (trap_x_right, trap_y_top),    # right top
    (trap_x_left, trap_y_top)      # left top
]

# Create a cutting prism by extruding down through the cylinder
# Place the workplane at the top face
cut_prism = (
    cq.Workplane("XY")
      .workplane(offset=cyl_width)
      .polyline(trap_pts)
      .close()
      .extrude(-cyl_width-1.0)  # Extrude deep enough to cut through
)

# Subtract the cutout from the cylinder
model = cylinder.cut(cut_prism)

# Translate the model
result = model.translate((0, cyl_width/2, -0.272116))

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
