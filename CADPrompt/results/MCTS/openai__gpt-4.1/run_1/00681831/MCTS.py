import cadquery as cq

# Parameters
diameter = 0.955953
width = 0.295686
trapezium_base = 0.163062
trapezium_top = 0.163062  # Isosceles, as per description
trapezium_height = diameter - 0.698688

# Calculate trapezium center y position (at top of circle)
circle_radius = diameter / 2
trapezium_y = circle_radius  # Place base at top edge

# Compute coordinates for trapezium
# Base (bottom of trapezium) is at y = circle_radius
# Top (top of trapezium) is at y = circle_radius - trapezium_height
base_y = circle_radius
base_half = trapezium_base / 2

top_y = circle_radius - trapezium_height
top_half = trapezium_top / 2

# Trapezium vertices (clockwise, starting from left base)
trapezium_pts = [
    (-base_half, base_y),  # left base
    ( base_half, base_y),  # right base
    ( top_half, top_y),    # right top
    (-top_half, top_y)     # left top
]

# --- FIX: order of operations for cut ---
# Extrude the base circle first to get a solid
solid = cq.Workplane("XY").circle(diameter/2).extrude(width)

# Create the trapezium solid to cut: extrude through the entire object
trapezium_cut = (
    cq.Workplane("XY")
    .polyline(trapezium_pts).close()
    .extrude(width*2)  # Extrude more than width to fully cut through
    .translate((0, 0, -width/2))  # Center the cut through the base solid
)

# Cut the trapezium from the solid
solid = solid.cut(trapezium_cut)

# Translate as specified (0, width/2, -0.272116)
solid = solid.translate((0, width/2, -0.272116))

# Export to STL
solid.val().exportStl("MCTS.stl")