import cadquery as cq
import math

# Step 1: Create a sketch of a circle with a diameter of 0.988192 units on the XY plane.
result = cq.Workplane('XY').circle(0.988192 / 2)

# Step 2: Extrude the circular sketch to a height of 0.75 units to form the cylinder.
result = result.extrude(0.75)

# Step 3: Sketch a regular octagon with a diameter of 0.79436 units centered on the top face, then cut through the cylinder.
# The "diameter" refers to the distance across flats for a regular octagon.
def octagon(center, diameter):
    # For a regular octagon, the distance across flats D = 2 * r * cos(pi/8)
    r = diameter / (2 * math.cos(math.pi / 8))
    points = []
    for i in range(8):
        angle = math.pi / 4 * i
        x = center[0] + r * math.cos(angle)
        y = center[1] + r * math.sin(angle)
        points.append((x, y))
    return points

oct_points = octagon((0, 0), 0.79436)
result = result.faces('>Z').workplane().polyline(oct_points).close().cutBlind(-0.75)

result.val().exportStl("MCTS_with_CoT.stl")