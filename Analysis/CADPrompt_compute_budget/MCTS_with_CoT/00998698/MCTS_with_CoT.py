import cadquery as cq
import math

# Parameters
rect_width = 0.5
rect_height = 0.433013
extrude_thickness = 0.125
hex_diameter = 0.5
hex_radius = hex_diameter / 2
hex_height = 0.75

# Calculate side trim to create an octagon from the rectangle
# The cut will be along the diagonal at each corner; let's compute the distance to cut off:
# For a rectangle, to create a regular octagon, the corner triangles have legs of length 'a'.
# The formula for 'a' at each corner is: a = (min(w, h) - (min(w, h) / (1 + math.sqrt(2)))) / 2
# But since the octagon is inscribed, we can use tan(22.5 deg) (since each exterior angle is 45 deg)
# For a rectangle, the amount to trim at each corner so that the distance between parallel sides is preserved:
# Let's use an offset, which is determined so that after trimming, the distance between two parallel sides equals original minus 2*offset.
# For regular octagon inscribed in rectangle: offset = min(rect_width, rect_height) * (1 - 1 / math.sqrt(2)) / 2
# But here, since description asks for 'small' triangles, let's choose a reasonable value, e.g. 0.0625 units.
trim = 0.0625

# Define the rectangle with triangles cut at each corner to form an octagon
pts = [
    (rect_width / 2 - trim, rect_height / 2),
    (rect_width / 2, rect_height / 2 - trim),
    (rect_width / 2, -rect_height / 2 + trim),
    (rect_width / 2 - trim, -rect_height / 2),
    (-rect_width / 2 + trim, -rect_height / 2),
    (-rect_width / 2, -rect_height / 2 + trim),
    (-rect_width / 2, rect_height / 2 - trim),
    (-rect_width / 2 + trim, rect_height / 2)
]

result = cq.Workplane("XY").polyline(pts).close().extrude(extrude_thickness)

# Calculate centers for hexagonal legs
# Place the hexagons centered on the two narrow ends (width = 0.5, so along Y)
# The centers are at (0, y), where y is +/- (rect_height/2)
hex_centers = [
    (0, rect_height / 2),
    (0, -rect_height / 2)
]

# Create the two hexagonal legs
for center in hex_centers:
    hex_prism = (
        cq.Workplane("XY")
        .moveTo(center[0], center[1])
        .polygon(6, hex_diameter)
        .extrude(hex_height)
    )
    # Attach to the bottom of the desk (extrude downward from the bottom surface)
    hex_prism = hex_prism.translate((0, 0, -hex_height))
    result = result.union(hex_prism)

result.val().exportStl("MCTS_with_CoT.stl")