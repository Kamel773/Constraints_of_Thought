import cadquery as cq

# Dimensions
length = 0.051687  # Long side of rectangle
width = 0.120604   # Short side of rectangle
extrude_height = 0.75

# Trapezium dimensions
trap_base = width           # The base matches the short edge of the rectangle
trap_top = trap_base / 2   # Let's make the top half the base for clear isosceles shape
trap_height = 0.03         # Arbitrary height for the trapezium, can be adjusted

# Create the rectangle as a list of points (clockwise)
rect_pts = [
    (-length/2, -width/2),
    (length/2, -width/2),
    (length/2, width/2),
    (-length/2, width/2)
]

# Trapezium points (isosceles, long base attached to rectangle top edge)
trap_pts = [
    (-length/2, width/2),                          # Left base (shared with rectangle top left)
    (length/2, width/2),                           # Right base (shared with rectangle top right)
    (length/2 - (length-trap_top)/2, width/2 + trap_height),   # Right top
    (-length/2 + (length-trap_top)/2, width/2 + trap_height)   # Left top
]

# Combine both outlines into a single closed wire (rectangle + trapezium, do not repeat shared corners)
outline_pts = rect_pts + [trap_pts[2], trap_pts[3], rect_pts[0]]

# Create the profile by drawing the combined outline as a polyline and closing it
profile = cq.Workplane("XY").polyline(outline_pts).close()

# Extrude the combined profile
solid = profile.extrude(extrude_height)

# Export as STL
solid.val().exportStl("CoT_RS.stl")
