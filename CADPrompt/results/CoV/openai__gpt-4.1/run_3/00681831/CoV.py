import cadquery as cq

diameter = 0.955953
width = 0.295686
trap_base = 0.163062
offset = 0.698688
trap_height = diameter - offset
circle_radius = diameter / 2
trap_center_y = circle_radius - trap_height / 2

# Create circle as base solid
base = cq.Workplane('XY').circle(circle_radius).extrude(width)

# Create trapezoidal rectangle as base solid
trap = (
    cq.Workplane('XY')
    .rect(trap_base, trap_height)
    .translate((0, trap_center_y, 0))
    .extrude(width)
)

# Union both solids together
result = base.union(trap)

# Translate final solid
result = result.translate((0, width / 2, -0.272116))

# Export to STL
result.val().exportStl('CoV.stl')