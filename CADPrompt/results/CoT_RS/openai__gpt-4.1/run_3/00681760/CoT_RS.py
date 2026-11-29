import cadquery as cq

# Rectangle (block) parameters
rect_length = 0.525
rect_width = 0.75
rect_height = 0.1125

# Trapezium parameters
trap_long_base = rect_length
trap_short_base = 0.3
trap_height = rect_height
trap_thickness = rect_width  # extrude along width

# Create the base rectangular block
block = cq.Workplane('XY').box(rect_length, rect_width, rect_height, centered=(True, True, False))

# Trapezium profile points (drawn in the XZ plane, with Y=0)
# We'll align the smaller base flush with the rectangle's +X edge, and center along Y
# 1. Place the rectangle such that its bottom face is at Z=0
# 2. The trapezium will be placed on top, its bottom edge at Z=rect_height

trap_y0 = -trap_short_base/2
trap_y1 = trap_short_base/2
trap_y2 = trap_long_base/2
trap_y3 = -trap_long_base/2

# We'll draw the trapezium in the XZ plane, then extrude along Y
# Place short base at X=0, long base at X=trap_height
# So, points: (0, trap_y0), (0, trap_y1), (trap_height, trap_y2), (trap_height, trap_y3)

trapezium_profile = (
    cq.Workplane('XZ', origin=(0,0,rect_height))
    .polyline([
        (0, trap_y0),           # short base left
        (0, trap_y1),           # short base right
        (trap_height, trap_y2), # long base right
        (trap_height, trap_y3), # long base left
        (0, trap_y0)            # close
    ])
    .close()
)

# Extrude the trapezium profile along Y (width direction)
trap_solid = trapezium_profile.extrude(trap_thickness, both=False)

# The trapezium needs to be positioned:
# - With its short base attached to the +X edge of the rectangle, i.e. X=rect_length/2
# - Centered along Y with the rectangle
# - bottom face at Z=rect_height (on top of the rectangle)
# So, translate trapezium:
#   X: move so that the short base at X=0 aligns with X=rect_length/2
#   Y: already centered
#   Z: already at rect_height
trap_solid = trap_solid.translate((rect_length/2, 0, 0))

# Combine the block and trapezium
result = block.union(trap_solid)

# Export as STL
result.val().exportStl("CoT_RS.stl")
