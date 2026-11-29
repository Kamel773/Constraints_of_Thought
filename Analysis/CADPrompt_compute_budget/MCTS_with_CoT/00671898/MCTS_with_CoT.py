import cadquery as cq
# Mountain profile points (x, y)
# Start at leftmost base (0, 0), then up to first peak, down to first trough, up to center peak, down to second trough, up to third peak, end at rightmost base (total_base, 0)
base_width = 0.676776
points = [
    (0, 0),  # left base
    (0.102138, 0.102138),  # first peak
    (0.20312, 0.059507),   # first trough
    (0.338388, 0.135891),  # center (equilateral) peak
    (0.474136, 0.05773),   # second trough
    (0.58788, 0.089704),   # third peak
    (base_width, 0)        # right base
]
# Create the 2D profile by connecting the points
profile = cq.Workplane("XY").polyline(points).close()
# Extrude the profile
mountain = profile.extrude(0.75)
# Translate along x-axis
mountain = mountain.translate((-0.349931, 0, 0))
# Export as STL
mountain.val().exportStl("MCTS_with_CoT.stl")