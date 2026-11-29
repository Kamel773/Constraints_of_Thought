import cadquery as cq

# Parameters
cyl_diam = 0.955953
cyl_width = 0.295686
trap_base = 0.163062  # base and top length
trap_height = cyl_diam - 0.698688

# Draw the base circle
wp = cq.Workplane("XY")
profile = wp.circle(cyl_diam/2)
# Extrude to create the cylinder
cylinder = profile.extrude(cyl_width)

# Calculate trapezium points (isosceles, base and top length are the same)
# Centered on X axis, at the top face (Z = cyl_width)
# The trapezium is to be cut from the top, so we create a cutting prism
trap_y = cyl_diam/2  # y position of the top of the cylinder
trap_x0 = -trap_base/2
trap_x1 = trap_base/2
trap_z_top = cyl_width  # top face
trap_z_base = cyl_width  # base at top face
trap_z_trap = cyl_width - 0.0001  # Make sure cutting prism fully subtracts (tiny overlap)

# Trapezium base is at y = trap_y, top is at y = trap_y - trap_height
trap_pts = [
    (trap_x0, trap_y),
    (trap_x1, trap_y),
    (trap_x1, trap_y - trap_height),
    (trap_x0, trap_y - trap_height)
]

# Create the trapezium as a workplane at the top face
trapezium = (
    cq.Workplane("XY")
    .workplane(offset=cyl_width)
    .polyline(trap_pts)
    .close()
    .extrude(-cyl_width-1.0, both=False)  # extrude deep enough to cut through
)

# Cut the trapezium from the cylinder
model = cylinder.cut(trapezium)

# Translate the model
result = model.translate((0, cyl_width/2, -0.272116))

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
