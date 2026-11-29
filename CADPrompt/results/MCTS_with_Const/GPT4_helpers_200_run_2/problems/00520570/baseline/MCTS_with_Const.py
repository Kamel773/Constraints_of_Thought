import cadquery as cq

# Trapezoid parameters (in meters)
base_width = 0.767871
# bottom width
top_width = 1.04978
height = 0.576632
length = 0.012814

# Centered about origin, so base and top are centered on X, height along Y
# Define the four points of the isosceles trapezoid (2D sketch on XY plane)
hb = base_width / 2
ht = top_width / 2
h = height / 2

# Points: bottom-left, bottom-right, top-right, top-left (CCW)
points = [
    (-hb, -h),
    (hb, -h),
    (ht, h),
    (-ht, h)
]

# Create the 2D trapezoid profile
wp = cq.Workplane("XY").polyline(points).close()

# Extrude symmetrically about the midplane in Z
result = wp.extrude(length, both=True)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
