import cadquery as cq

# Dimensions
total_width = 1.30586
rect_height = 0.616516
total_height = 1.25576
extrude_height = 0.023051
corner_tri_base = 0.019678
corner_tri_height = 0.101205

# Calculate triangle (pentagon tip) height
triangle_height = total_height - rect_height

# Rectangle base points
rect_bl = (0, 0) # bottom left
rect_br = (total_width, 0) # bottom right
rect_tr = (total_width, rect_height) # top right
rect_tl = (0, rect_height) # top left

# Triangle top tip
triangle_tip = (total_width/2, total_height)

# Start a sketch
sk = (
    cq.Sketch()
    .segment(rect_bl, rect_br)
    .segment(rect_br, rect_tr)
    .segment(rect_tr, rect_tl)
    .segment(rect_tl, rect_bl)
    .assemble()
    .polygon([rect_tl, rect_tr, triangle_tip])
)

# Cut out small triangles from bottom-left and bottom-right corners
# Bottom-left corner triangle points
bl_tri_p1 = rect_bl
bl_tri_p2 = (rect_bl[0] + corner_tri_base, rect_bl[1])
bl_tri_p3 = (rect_bl[0], rect_bl[1] + corner_tri_height)

# Bottom-right corner triangle points
br_tri_p1 = rect_br
br_tri_p2 = (rect_br[0] - corner_tri_base, rect_br[1])
br_tri_p3 = (rect_br[0], rect_br[1] + corner_tri_height)

sk = (
    sk
    .polygon([bl_tri_p1, bl_tri_p2, bl_tri_p3], mode='s')
    .polygon([br_tri_p1, br_tri_p2, br_tri_p3], mode='s')
)

# Make a workplane and extrude
plate = (
    cq.Workplane("XY")
    .placeSketch(sk)
    .extrude(extrude_height)
)

# Rotate by -90 deg around Z and translate to center
plate = (
    plate
    .rotate((0, 0, 0), (0, 0, 1), -90)
    .translate((0.605354, -0.75, 0))
)

# Export
plate.val().exportStl("ToT.stl")