import cadquery as cq

# Dimensions
rect_length = 0.525
rect_width = 0.75
rect_height = 0.1125
trap_long_base = rect_length  # 0.525
trap_short_base = 0.3
trap_height = rect_height      # 0.1125
extrude_width = rect_width    # 0.75

def make_block():
    # Centered at origin
    return cq.Workplane("XY").box(rect_length, rect_width, rect_height)

def make_trapezoidal_prism():
    # Trapezium profile:
    # Place the smaller (short) base flush to the +Z face (top) of the block, centered on X.
    # The longer base is above, at trap_height above the block (i.e., sits fully above block).
    # The prism is extruded the same width as the block, centered on Y.
    z0 = rect_height / 2  # top of block
    z1 = z0 + trap_height  # top of trapezium
    y0 = -rect_width / 2
    y1 = rect_width / 2
    # X positions for short and long bases
    short_half = trap_short_base / 2
    long_half = trap_long_base / 2
    # The trapezium profile is in the XZ plane; extrude along Y
    points = [
        (-short_half, z0),
        (short_half, z0),
        (long_half, z1),
        (-long_half, z1)
    ]
    prism = (
        cq.Workplane("XZ")
        .center(0, z0)  # Centered so short base sits flush on top of block
        .polyline(points)
        .close()
        .extrude(rect_width)
    )
    return prism

block = make_block()
trap_prism = make_trapezoidal_prism()
# Move the trapezoidal prism so its short base sits flush on top of the block
# The block is centered at origin; its top face is at Z=+rect_height/2
# The trapezoidal prism as constructed is already aligned: its short base at Z=+rect_height/2
# So just union them
tiered = block.union(trap_prism)

result = tiered
result.val().exportStl("MCTS_with_Const.stl")
