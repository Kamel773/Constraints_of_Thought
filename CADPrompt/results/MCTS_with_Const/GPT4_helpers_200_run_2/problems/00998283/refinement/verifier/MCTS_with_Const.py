import cadquery as cq
# The original request: extrude the trapezium (base 0.3, top 0.225, height 0.1875) by 0.75 units to form a prism. The 0.75 extrusion is the long direction (y-axis), so the trapezium profile is in the XZ plane.
# Trapezium parameters
base = 0.3
_top = 0.225
height = 0.1875
extrude_len = 0.75
# Calculate horizontal offset for top edge
half_base = base / 2
half_top = _top / 2
delta = half_base - half_top
# Trapezium 2D sketch points (in XZ plane, centered at origin):
# Bottom base at z = -height/2, top base at z = +height/2
pts = [
    (-half_base, -height/2),  # left-bottom
    (half_base, -height/2),   # right-bottom
    (half_top,  height/2),    # right-top
    (-half_top, height/2),    # left-top
]
# Build the prism by extruding along Y
result = (
    cq.Workplane("XZ")
    .polyline(pts)
    .close()
    .extrude(extrude_len, both=False)
)
# Export to STL
result.val().exportStl("MCTS_with_Const.stl")
