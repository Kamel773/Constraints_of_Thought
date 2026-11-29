import cadquery as cq

# Parameters
rect_length = 0.477273  # X direction (width of base)
rect_height = 0.2727275  # Y direction (height of rectangle)
tri_base = 0.204545      # Length of the triangle's base
prism_width = 0.75       # Extrusion width (Z direction)

# Coordinates for rectangle (centered at (0, 0))
half_rect_length = rect_length / 2
half_rect_height = rect_height / 2

# Rectangle corners (starting at bottom left, counterclockwise)
p1 = (-half_rect_length, -half_rect_height)
p2 = ( half_rect_length, -half_rect_height)
p3 = ( half_rect_length,  half_rect_height)
p4 = (-half_rect_length,  half_rect_height)

# Triangle base centered on top edge of rectangle
top_edge_y = half_rect_height
half_tri_base = tri_base / 2

# Triangle base points (centered along rectangle's top edge)
p5 = (-half_tri_base, top_edge_y)
p6 = ( half_tri_base, top_edge_y)

# Triangle apex (above the rectangle)
# The apex should be placed so that the triangle is isosceles, but height not specified. We'll infer a natural pentagon:
# Let's compute the apex such that the two non-base sides of the triangle connect to the top corners of the rectangle
# That is, the pentagon's upper vertices are the two top corners of the rectangle, and between them, the triangle rises.

# Find the x-coordinates of p3 (right top corner) and p4 (left top corner)
# p3: (half_rect_length, half_rect_height)
# p4: (-half_rect_length, half_rect_height)
# The triangle base is inside the rectangle, so connect base points to apex.

# The apex is vertically above the center, at y > top_edge_y. Let's calculate its x as 0 (centered), and y as follows:
# The triangle's sides go from p5 and p6 to the apex. Let the apex be at (0, y_apex).
# The triangle height is up to the designer; for a symmetric pentagon, let's make the apex so that the sides from p5 and p6 reach up at a 60-deg angle (arbitrary, but plausible for a typical pentagon shape). 
# Alternatively, since not specified, we can simply choose the apex such that the triangle's sides connect nicely. One reasonable approach would be to set the triangle's height equal to the rectangle's height, so the pentagon is not too sharp.

tri_height = rect_height  # Set triangle height equal to rectangle height
y_apex = top_edge_y + tri_height
apex = (0, y_apex)

# Construct the pentagonal profile as a closed wire (rectangle + triangle)
pnts = [p1, p2, p3, p6, apex, p5, p4, p1]

result = (
    cq.Workplane("XY")
    .polyline(pnts)
    .close()
    .extrude(prism_width)
)

result.val().exportStl("MCTS.stl")