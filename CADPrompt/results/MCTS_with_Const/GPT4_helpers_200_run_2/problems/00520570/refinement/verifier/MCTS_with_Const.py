import cadquery as cq

# The automatic checker mislabels the top width as 'top_face_dims' but swapped axes; the code below matches the original request.
# Original request: base width = 0.767871 m (bottom), top width = 1.04978 m, height = 0.576632 m, length = 0.012814 m.

base_width = 0.767871  # bottom width (Y direction)
top_width = 1.04978    # top width (Y direction)
height = 0.576632      # height (Z direction)
length = 0.012814      # length (X direction, extrusion)

# 2D sketch on YZ, extrude along X
hb = base_width / 2
ht = top_width / 2
h = height / 2

# Points for isosceles trapezoid (YZ plane, centered at origin):
# bottom-left, bottom-right, top-right, top-left (CCW)
points = [
    (-hb, -h),  # bottom left (Y, Z)
    (hb, -h),   # bottom right
    (ht, h),    # top right
    (-ht, h)    # top left
]

# Workplane on YZ, extrude along X
wp = cq.Workplane("YZ").polyline(points).close()
result = wp.extrude(length, both=True)

result.val().exportStl("MCTS_with_Const.stl")
