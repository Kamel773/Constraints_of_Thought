import cadquery as cq

# Dimensions
rect_length = 0.525
rect_width = 0.75
rect_height = 0.1125
trap_long_base = rect_length
trap_short_base = 0.3
trap_height = rect_height
extrude_depth = rect_width

# Create rectangular base, centered at origin
base = cq.Workplane("XY").box(rect_length, rect_width, rect_height)

# Create trapezium profile in 2D (XY), centered on origin
# The longer base is along X, shorter base is parallel to it, above by trap_height
# Vertices: bottom left, bottom right, top right, top left
trap_points = [
    (-trap_long_base/2, 0),
    (trap_long_base/2, 0),
    (trap_short_base/2, trap_height),
    (-trap_short_base/2, trap_height)
]

trapezium = (
    cq.Workplane("XY")
    .polyline(trap_points)
    .close()
)

# Position the trapezium so its shorter base is flush with one long edge of the rectangle (top face)
# The rectangle's top face is at Z = +rect_height/2
# We'll extrude the trapezium profile along Y by rect_width
# Place the trapezium so that its shorter base is exactly at Z = +rect_height/2, and centered in Y
trapezium = (
    trapezium
    .translate((0, 0, rect_height/2))
    .extrude(rect_width, both=False)
    .translate((0, 0, 0))
)

# The extruded trapezium needs to be moved so its shorter base sits flush and aligned with the long edge of the base block
# The shorter base is at Z = rect_height/2 (top of base), and its Y range is from -trap_short_base/2 to +trap_short_base/2
# The rectangle's Y extents are -rect_width/2 to +rect_width/2
# To center the trapezium on the rectangle in Y, no translation needed in Y

# Combine both solids
result = base.union(trapezium)

result.val().exportStl("MCTS_with_CoT.stl")