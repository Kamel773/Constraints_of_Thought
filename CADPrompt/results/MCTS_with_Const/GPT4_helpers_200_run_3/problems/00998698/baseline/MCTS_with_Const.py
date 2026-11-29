import cadquery as cq
import math

# Parameters
rect_x = 0.5
rect_y = 0.433013
extrude_thickness = 0.125
hex_diameter = 0.5
hex_radius = hex_diameter / 2
leg_extrude = 0.75

# The amount to cut at each corner to form octagon: adjacent legs of the right triangle
# Since the rectangle is almost a regular hexagon's bounding box, but we want a regular octagon, we must cut equal right triangles from each corner.
# Let's compute the triangle leg by difference between rectangle and octagon, but for simplicity, use the minimal rectangle side * 0.25 for a visually appropriate notch
corner_cut = min(rect_x, rect_y) * 0.125

# Rectangle corners
pA = (-rect_x/2, -rect_y/2)
pB = ( rect_x/2, -rect_y/2)
pC = ( rect_x/2,  rect_y/2)
pD = (-rect_x/2,  rect_y/2)

# Octagon points (by cutting a right triangle at each corner)
def octagon_points(px, py, d):
    return [
        (px+d, py),
        (px, py+d),
    ]
# Ordered points for octagon, CCW starting lower left
pts = []
pts += octagon_points(pA[0], pA[1], corner_cut)
pts += octagon_points(pB[0], pB[1], -corner_cut)[::-1]
pts += octagon_points(pC[0], pC[1], -corner_cut)
pts += octagon_points(pD[0], pD[1], corner_cut)[::-1]

# Build octagonal desk top
result = cq.Workplane("XY").polyline(pts + [pts[0]]).close().extrude(extrude_thickness)

# Identify centers of short edges (ends) for hex legs
# Determine orientation: the short sides are along Y axis, so legs go at midpoints of (+-rect_x/2, 0)
leg_centers = [(-rect_x/2, 0), (rect_x/2, 0)]

# Add hexagonal legs at both ends
for center in leg_centers:
    # Draw hexagon centered at the edge, on the top surface
    face = result.faces("<Z").workplane(centerOption="CenterOfMass").center(center[0], center[1])
    result = face.polygon(6, hex_diameter).extrude(leg_extrude)

result.val().exportStl("MCTS_with_Const.stl")