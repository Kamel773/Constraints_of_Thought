import cadquery as cq

# Dimensions
rect_length = 0.525
rect_width = 0.75
rect_height = 0.1125
trap_long_base = rect_length
trap_short_base = 0.3
trap_height = rect_height
extrude_depth = rect_width

# Step 1: Create the rectangular base, centered on the XY plane
base = (
    cq.Workplane("XY")
    .box(rect_length, rect_width, rect_height, centered=(True, True, False))
)

# Step 2: Create the trapezium profile
# The trapezium will be sketched on the top face of the rectangle
# We'll define its coordinates so that its short base is flush with one long edge
# and it is centered along the width (Y axis)

def trapezium_points(long_base, short_base, height):
    # Place the short base at y=0 (to attach to the rectangle's long edge),
    # and center everything on the Y axis
    y0 = -height  # bottom of trapezium (will sit on rectangle top)
    y1 = 0  # top of trapezium (will attach to rectangle top)
    x_short1 = -short_base/2
    x_short2 = short_base/2
    x_long1 = -long_base/2
    x_long2 = long_base/2
    # Points: bottom left, bottom right, top right, top left
    return [
        (x_long1, y0),   # bottom left
        (x_long2, y0),   # bottom right
        (x_short2, y1),  # top right
        (x_short1, y1)   # top left
    ]

trap_pts = trapezium_points(trap_long_base, trap_short_base, trap_height)

# Step 3: Position the trapezium so its short base is flush with the rectangle's top face long edge
# The rectangle's top face is at Z = rect_height
# The trapezium's short base should sit flush on the +X long edge of the rectangle's top face
# We'll extrude the trapezium along the Y axis by rect_width

# To align it, we'll place its short base at Z = rect_height and X = 0 (centered on X),
# and center it along Y

# Step 4: Build the trapezium sketch in its own workplane
trapezium_profile = (
    cq.Workplane("XY")
    .polyline(trap_pts)
    .close()
)

# Step 5: Extrude the trapezium profile to make the prism
trapezium_prism = (
    trapezium_profile
    .extrude(rect_width, both=False)
)

# Step 6: Position the extruded trapezium
# The short base is at Y=0 in the sketch, so after extrusion it goes from Y=0 to Y=rect_width
# The rectangle base goes from Z=0 to Z=rect_height and is centered on X and Y
# The top face of the rectangle is at Z=rect_height
# We want the trapezium's short base to sit on the rectangle's top face, with its extrude direction matching the rectangle's width (Y direction)

# Move the trapezium up to sit on top of the rectangle, and shift it so it is flush with the rectangle's long edge at Y=-(rect_width/2)
trapezium_prism = (
    trapezium_prism.translate((0, -rect_width/2, rect_height))
)

# Step 7: Combine the rectangle and the extruded trapezium
result = base.union(trapezium_prism)

# Export
result.val().exportStl("Const.stl")