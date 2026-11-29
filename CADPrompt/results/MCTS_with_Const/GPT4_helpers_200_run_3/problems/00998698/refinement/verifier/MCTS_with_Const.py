import cadquery as cq
import math

# Parameters
rect_x = 0.5
rect_y = 0.433013
extrude_thickness = 0.125
hex_diameter = 0.5
hex_radius = hex_diameter / 2
leg_extrude = 0.75

# The amount to cut at each corner to form octagon
corner_cut = min(rect_x, rect_y) * 0.125

# Rectangle corners
pA = (-rect_x/2, -rect_y/2)
pB = ( rect_x/2, -rect_y/2)
pC = ( rect_x/2,  rect_y/2)
pD = (-rect_x/2,  rect_y/2)

def octagon_points(px, py, d):
    return [
        (px + d, py),
        (px, py + d)
    ]

# Ordered points for octagon, CCW starting lower left
pts = []
pts += octagon_points(pA[0], pA[1], corner_cut)
pts += list(reversed(octagon_points(pB[0], pB[1], -corner_cut)))
pts += octagon_points(pC[0], pC[1], -corner_cut)
pts += list(reversed(octagon_points(pD[0], pD[1], corner_cut)))

# Build octagonal desk top
result = cq.Workplane("XY").polyline(pts + [pts[0]]).close().extrude(extrude_thickness)

# Centers of short edges (ends) for hex legs
leg_centers = [(-rect_x/2, 0), (rect_x/2, 0)]

for center in leg_centers:
    # The hexagons should be centered at the ends, flush with the desk top
    # Place workplane on end face (XY plane, at the end, on bottom of octagon)
    face = result.faces("<Z").workplane(offset=0)
    face = face.center(center[0], center[1])
    result = result.union(
        face.polygon(6, hex_diameter).extrude(leg_extrude)
    )

result.val().exportStl("MCTS_with_Const.stl")
