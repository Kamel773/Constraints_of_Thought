import cadquery as cq

# Dimensions (in meters)
bottom_width = 0.767871
top_width = 1.04978
height = 0.576632
depth = 0.012814

# Calculate half-widths for easier point placement
bw2 = bottom_width / 2.0

# Trapezoid points (centered at origin on XY plane)
# Bottom edge at y = -height/2, top edge at y = +height/2
points = [
    (-bw2, -height/2),             # Bottom left
    (bw2, -height/2),              # Bottom right
    (top_width/2, height/2),       # Top right
    (-top_width/2, height/2)       # Top left
]

# Sketch trapezoid on XY plane, close the loop
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(depth)
)

# Rotate for 'proper orientation' (assume rotate 90 deg around X to stand up on its back)
result = result.rotate((0,0,0), (1,0,0), 90)

# Optionally, adjust translation if required (not specified further)

# Export to STL
result.val().exportStl("MCTS.stl")