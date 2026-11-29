import cadquery as cq
import math

# Parameters
desk_x = 0.5
# Height of regular hexagon with diameter 0.5
# Height = s * sqrt(3), s = 0.5/2 = 0.25, height = 0.25*sqrt(3) = 0.433013
# So desk_y = 0.433013
# But the request is for a rectangle of those dimensions.
desk_y = 0.433013
extrude_thickness = 0.125
hex_diameter = 0.5
hex_radius = hex_diameter / 2
leg_extrude = 0.75

# To make the octagonal surface, cut right triangles from each corner
# Let's figure out the cut so that the resulting surface is an octagon, not a regular one, but rectangle with four triangles cut off
# We'll cut right angle triangles at each corner, each with legs 'cut_len'
cut_frac = 0.125 # fraction of shortest side
cut_len = min(desk_x, desk_y) * cut_frac

# Rectangle corners
pA = (-desk_x/2, -desk_y/2)
pB = ( desk_x/2, -desk_y/2)
pC = ( desk_x/2,  desk_y/2)
pD = (-desk_x/2,  desk_y/2)

# Build octagon points, CCW from bottom left
pts = [
    (pA[0] + cut_len, pA[1]),
    (pB[0] - cut_len, pB[1]),
    (pB[0], pB[1] + cut_len),
    (pC[0], pC[1] - cut_len),
    (pC[0] - cut_len, pC[1]),
    (pD[0] + cut_len, pD[1]),
    (pD[0], pD[1] - cut_len),
    (pA[0], pA[1] + cut_len),
]

# Build the desk top
result = cq.Workplane("XY").polyline(pts).close().extrude(extrude_thickness)

# Centers of short edges (ends) for hex legs
# For a rectangle, the short edges are at x = +/-desk_x/2, centered along y
leg_centers = [(-desk_x/2, 0), (desk_x/2, 0)]

# For each leg, draw a hexagon on the top face, centered at the end, extrude outwards (from the face, away from the desk)
for center in leg_centers:
    # Get face at the end; extrude from the side, not from top
    # Identify the side face at x = center[0]
    # Find the face whose center x coordinate is closest to center[0]
    side_face = min(
        result.faces("|X").vals(),
        key=lambda f: abs(f.Center().x - center[0])
    )
    # Workplane on side face, centered at the y,z location
    # We want the workplane's origin at (center[0], 0, extrude_thickness/2)
    # Get the face's center for correct placement
    fp = cq.Workplane(obj=side_face)
    # On this workplane, center at (0,0), draw hexagon of correct size
    # Extrude outwards (leg_extrude)
    # For the left side, extrude negative X; for right side, extrude positive X
    direction = 1 if center[0] > 0 else -1
    result = result.union(
        fp.center(0, 0).polygon(6, hex_diameter).extrude(leg_extrude * direction)
    )

result.val().exportStl("MCTS_with_Const.stl")
