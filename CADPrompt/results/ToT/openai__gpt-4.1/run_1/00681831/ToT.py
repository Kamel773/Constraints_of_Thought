import cadquery as cq

# Parameters
diameter = 0.955953
width = 0.295686
trapezium_base = 0.163062
trapezium_top = 0.163062  # same as base, so it's a rectangle
trapezium_height = diameter - 0.698688

# Center point for the trapezium cut (at the top of the circle)
circle_radius = diameter / 2
trapezium_y = circle_radius - trapezium_height / 2  # center the trapezium vertically at the top

# Create the base circle
result = (
    cq.Workplane("XY")
    .circle(circle_radius)
    .extrude(width)
)

# Create the trapezium profile for cutting
# It's a rectangle since top == base, width=trapezium_base, height=trapezium_height
trapezium = (
    cq.Workplane("XY")
    .center(0, circle_radius - trapezium_height / 2)
    .rect(trapezium_base, trapezium_height)
    .extrude(width + 1)  # extrude a bit more than the cylinder width to ensure cut
)

# Cut the trapezium from the cylinder
result = result.cut(trapezium)

# Translate as specified
result = result.translate((0, width / 2, -0.272116))

# Export
result.val().exportStl("ToT.stl")