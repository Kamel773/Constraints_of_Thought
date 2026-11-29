import cadquery as cq
# Step heights
h0 = 0.25
h1 = 0.25
h2 = 0.25
# Step lengths
l0 = 0.75
l1 = 0.5
l2 = 0.25
# Constant width
w = 0.5
# Build profile points, starting at bottom-left and going counterclockwise
pts = [
    (0, 0),                 # bottom-left of first step
    (l0, 0),                # bottom-right of first step
    (l0, h0),               # top-right of first step
    (l1, h0),               # bottom-right of second step
    (l1, h0 + h1),          # top-right of second step
    (l2, h0 + h1),          # bottom-right of third step
    (l2, h0 + h1 + h2),     # top-right of third step
    (0, h0 + h1 + h2),      # top-left overall
    (0, 0)                  # back to bottom-left to close
]
# Create the side profile
profile = cq.Workplane('XY').polyline(pts).close()
# Extrude the profile to a solid
result = profile.extrude(w)
# Move the part to the specified location
result = result.translate((0.375, -0.25, -0.020659))
# Export as STL
result.val().exportStl('MCTS_with_Const.stl')