import cadquery as cq

# Dimensions
rect_length = 0.120604  # Along X
rect_width = 0.051687   # Along Y
extrude_height = 0.75

# Trapezium dimensions
t_base = rect_width      # Base of trapezium, attached to rectangle
trap_height = 0.03      # Arbitrary trapezium height (along Y beyond rectangle)
top_base = 0.03         # Top base of the trapezium

# Create the rectangle sketch
result = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
)

# Coordinates for the trapezium (attached at the +Y edge)
half_rect_length = rect_length / 2
half_base = t_base / 2
half_top = top_base / 2

# The base of the trapezium is attached to the rectangle's +Y edge
# Trapezium points (starting from left base, counterclockwise):
# 1. Left base:  (-half_rect_length, rect_width/2)
# 2. Right base: ( half_rect_length, rect_width/2)
# 3. Right top:  ( half_top, rect_width/2 + trap_height)
# 4. Left top:   (-half_top, rect_width/2 + trap_height)
trap_pts = [
    (-half_rect_length, rect_width/2),         # base left
    ( half_rect_length, rect_width/2),         # base right
    ( half_top, rect_width/2 + trap_height),   # top right
    (-half_top, rect_width/2 + trap_height),   # top left
]

# Add the trapezium to the rectangle
result = (
    result
    .workplane()
    .polyline(trap_pts)
    .close()
)

# Extrude to final height
final = result.extrude(extrude_height)

# Export to STL
final.val().exportStl("ToT.stl")