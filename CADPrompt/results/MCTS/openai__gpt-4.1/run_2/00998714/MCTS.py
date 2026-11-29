import cadquery as cq
import math

# Triangle parameters
side = 0.929516
height = side * math.sqrt(3) / 2

diam = 0.619677
radius = diam / 2

p1 = (-side/2, 0)
p2 = (side/2, 0)
p3 = (0, -height)

# Build triangle wire
triangle = cq.Sketch().polygon([p1, p2, p3])

# Build semicircle sketch: flat edge along the base from (-radius, 0) to (radius, 0), arc below
def semicircle_sketch():
    s = cq.Sketch()
    # Draw the straight base
    s = s.segment((-radius, 0), (radius, 0))
    # Draw the arc: center at (0,0), start at (radius, 0), end at (-radius, 0)
    # s.arcBy() creates arc by center, s.arc() by endpoint: use arcThreePoints
    s = s.arcThreePoints((radius, 0), (0, -radius), (-radius, 0))
    return s

semicircle = semicircle_sketch()

# Subtract semicircle from triangle
profile = triangle - semicircle

# Extrude
result = profile.extrude(0.3)

# Export as STL
result.val().exportStl("MCTS.stl")