import cadquery as cq

# Parameters
diameter = 0.955953
width = 0.295686
trapezium_base = 0.163062
trapezium_top = trapezium_base  # Isosceles trapezium
trapezium_height = diameter - 0.698688

# Center positions
y_center = 0  # Center of circle at (0,0)
x_center = 0

# Y position of base of trapezium (top edge of circle)
y_trap_base = diameter / 2
# Y position of top of trapezium (further out from center)
y_trap_top = y_trap_base + trapezium_height

# Trapezium is centered on X axis
trap_base_y = y_trap_base
trap_top_y = y_trap_top
trap_base_half = trapezium_base / 2
trap_top_half = trapezium_top / 2

# Trapezium vertices (in XY plane)
trap_pts = [
    (x_center - trap_base_half, trap_base_y),  # Bottom left
    (x_center + trap_base_half, trap_base_y),  # Bottom right
    (x_center + trap_top_half, trap_top_y),    # Top right
    (x_center - trap_top_half, trap_top_y)     # Top left
]

# Start base circle
result = (
    cq.Workplane('XY')
    .circle(diameter / 2)
    .extrude(width)
)

# Cut the trapezium from the solid
# Project trapezium onto the face
result = (
    result.faces('>Z')
    .workplane()
    .polyline(trap_pts)
    .close()
    .cutBlind(-width)
)

# Translate to requested position
result = result.translate((0, width/2, -0.272116))

# Export
result.val().exportStl("ToT.stl")