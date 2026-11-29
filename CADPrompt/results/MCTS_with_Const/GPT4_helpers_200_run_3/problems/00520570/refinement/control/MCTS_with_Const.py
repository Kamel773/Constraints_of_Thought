import cadquery as cq

# Parameters in meters
base_width = 0.767871  # Bottom face width (X)
top_width = 1.04978    # Top face width (X)
height = 0.576632      # Height (Y)
length = 0.012814      # Length (Z, extrusion)

# The trapezoid profile is defined in the X-Y plane, extruded along Z
# We want the bottom edge at y=-height/2, top edge at y=+height/2
# The extrusion (length) is along the Z axis, centered at Z=0

bw2 = base_width / 2
h2 = height / 2
tw2 = top_width / 2
lz2 = length / 2

# Define the profile vertices (bottom left, bottom right, top right, top left)
profile_pts = [
    (-bw2, -h2),  # Bottom left
    (bw2, -h2),   # Bottom right
    (tw2, h2),    # Top right
    (-tw2, h2)    # Top left
]

# Create the 2D profile, then extrude along Z
result = cq.Workplane("XY").polyline(profile_pts).close().extrude(length, both=True)

# Export to STL
result.val().exportStl("MCTS_with_Const.stl")
