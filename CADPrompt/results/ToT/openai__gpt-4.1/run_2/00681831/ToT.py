import cadquery as cq

# Parameters
diameter = 0.955953
width = 0.295686
trapezium_base = 0.163062
trapezium_top = 0.163062
trapezium_height = diameter - 0.698688

# Start with a circle
doc = cq.Workplane("XY").circle(diameter / 2)

# Trapezium position: Cut from the 'top' of the circle (along +Y)
# Place the lower base at (centered at X=0, Y=diameter/2 - trapezium_height)
# The upper base is at Y=diameter/2

# Lower base Y
lower_base_y = diameter/2 - trapezium_height
upper_base_y = diameter/2

# Trapezium vertices (counterclockwise):
# 1: (-trapezium_base/2, lower_base_y)
# 2: (trapezium_base/2, lower_base_y)
# 3: (trapezium_top/2, upper_base_y)
# 4: (-trapezium_top/2, upper_base_y)

trapezium_pts = [
    (-trapezium_base/2, lower_base_y),
    (trapezium_base/2, lower_base_y),
    (trapezium_top/2, upper_base_y),
    (-trapezium_top/2, upper_base_y)
]

# Cut the trapezium from the circle by creating a closed wire and using cutBlind
# We'll extrude both, then subtract the extruded trapezium.

# Extrude the circle
disk = doc.extrude(width)

# Make a sketch for the trapezium at Z=0, extrude it through the disk (height = width + little extra)
trap = (
    cq.Workplane("XY")
    .polyline(trapezium_pts)
    .close()
    .extrude(width + 1)  # ensure the cut goes all the way
)

# Subtract the trapezium
result = disk.cut(trap)

# Translate as specified
result = result.translate((0, width/2, -0.272116))

# Export STL
result.val().exportStl("ToT.stl")