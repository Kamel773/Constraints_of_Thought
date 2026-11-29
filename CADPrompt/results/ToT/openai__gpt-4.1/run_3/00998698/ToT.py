import cadquery as cq
import math

# Parameters
top_length = 0.5
top_width = 0.433013
top_thickness = 0.125
hex_diameter = 0.5
hex_radius = hex_diameter / 2
leg_height = 0.75

# Calculate octagon cutout size (right triangles to clip corners)
# The rectangle has four right triangles cut from corners to form an octagon
# The triangle leg length is chosen so that the octagon sides are equal
# Let t = amount to cut off each corner
w = top_width
l = top_length
# For a regular octagon, the cut length t = (min(w,l) - s*sqrt(2)) / 2, s = octagon side length
# But since we want to cut equal right triangles from each corner, we can use:
t = (math.sqrt(2) - 1) * min(w, l) / (math.sqrt(2) + 1)
# For this rectangle, t = (sqrt(2) - 1)/(sqrt(2) + 1) * 0.433013 ~= 0.075

octagon_points = [
    ( t,        0),
    ( l-t,      0),
    ( l,      t),
    ( l,  w-t),
    ( l-t,    w),
    ( t,      w),
    ( 0,    w-t),
    ( 0,      t)
]

# Make the desk top as an extruded octagon
result = (
    cq.Workplane("XY")
    .polyline(octagon_points)
    .close()
    .extrude(top_thickness)
)

# Place hexagonal legs at each end (centered on the midpoints of the shorter sides)
# Find the center positions of the two ends
y_mid = top_width / 2
leg1_center = (0, y_mid, top_thickness/2)
leg2_center = (top_length, y_mid, top_thickness/2)

# Hexagon is regular, so use center at leg1_center and leg2_center
def add_hex_leg(obj, center):
    return (
        obj.union(
            cq.Workplane("XY")
            .moveTo(center[0], center[1])
            .workplane(offset=center[2])
            .polygon(6, hex_diameter)
            .extrude(leg_height)
        )
    )

# Add two legs
result = add_hex_leg(result, leg1_center)
result = add_hex_leg(result, leg2_center)

# Export STL
result.val().exportStl("ToT.stl")