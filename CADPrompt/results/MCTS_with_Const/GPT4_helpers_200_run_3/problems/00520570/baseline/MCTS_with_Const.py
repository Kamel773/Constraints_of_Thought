import cadquery as cq

# Parameters in meters
base_width = 0.767871
# Bottom width
top_width = 1.04978
height = 0.576632
length = 0.012814

# Centered at origin, so all extrude and polygon operations symmetric around (0,0)
# The trapezoid is in the XY plane, extruded along Z
# Bottom face at y = -height/2, top face at y = +height/2
# Top and bottom faces centered along X

# Vertices of the trapezoid profile (clockwise from bottom left):
h2 = height / 2
bw2 = base_width / 2

tw2 = top_width / 2
profile_pts = [
    (-bw2, -h2),  # Bottom left
    (bw2, -h2),   # Bottom right
    (tw2, h2),    # Top right
    (-tw2, h2)    # Top left
]

# Create solid
result = cq.Workplane("XY").polyline(profile_pts).close().extrude(length, both=True)

# Ensure the top face is at y = +height/2, and length is along Z
# No additional rotation needed as this matches requirements

# Export to STL
result.val().exportStl("MCTS_with_Const.stl")
