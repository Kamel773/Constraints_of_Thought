import cadquery as cq
import math

# Parameters
rect_width = 0.5
rect_height = 0.433013
corner_cut = 0.0625  # Length of the legs of the right triangle to cut
thickness = 0.125
hex_diameter = 0.5
hex_height = 0.75

# Helper function to create octagonal profile by cutting triangles off rectangle corners
def make_octagonal_face():
    # Start with rectangle
    r = cq.Workplane("XY").rect(rect_width, rect_height)
    # Calculate rectangle corners
    hw = rect_width / 2
    hh = rect_height / 2
    # Corner coordinates
    corners = [
        ( hw,  hh),
        ( hw, -hh),
        (-hw, -hh),
        (-hw,  hh)
    ]
    # For each corner, cut a small right triangle
    face = r.extrude(thickness)  # Create a thin solid "desk"
    for x, y in corners:
        # Determine direction for triangle cut
        dx = -corner_cut if x > 0 else corner_cut
        dy = -corner_cut if y > 0 else corner_cut
        # Triangle points: corner, along x, along y
        tri_pts = [
            (x, y),
            (x + dx, y),
            (x, y + dy)
        ]
        # Cut the triangle from the solid using a workplane at the correct height
        face = face.faces('>Z').workplane(centerOption='CenterOfMass').polyline(tri_pts + [tri_pts[0]]).close().cutBlind(-thickness - 0.01)
    return face

# 1. Make octagonal desktop (now as a solid already)
oct_surface = make_octagonal_face()

# 2. Place two hexagonal legs symmetrically on the ends
x_offset = (rect_width / 2) - (corner_cut / 2)
hex_radius = hex_diameter / 2
hex_center_height = thickness  # Place at top of desk

# First hex leg (right end)
hex1 = (
    cq.Workplane("XY")
      .center(x_offset, 0)
      .polygon(6, hex_diameter)
      .extrude(hex_height)
)
# Second hex leg (left end)
hex2 = (
    cq.Workplane("XY")
      .center(-x_offset, 0)
      .polygon(6, hex_diameter)
      .extrude(hex_height)
)

# Combine all parts
result = oct_surface.union(hex1).union(hex2)

# Export to STL
result.val().exportStl("MCTS.stl")