import cadquery as cq

# Dimensions
rect_length = 0.051687   # short side
rect_width = 0.120604    # long side
extrude_height = 0.75

# Trapezium dimensions
trap_base = rect_length  # base aligns with rectangle's short edge
trap_top = 0.025        # arbitrary top width, less than base, can be adjusted
trap_height = 0.030     # arbitrary height, can be adjusted

# Start a 2D workplane
sketch = cq.Workplane("XY")

# Draw rectangle, center at origin for symmetry
offset_y = rect_width/2
sketch = sketch.rect(rect_length, rect_width)

# Calculate the corner on which to attach the trapezium (attach to top edge, i.e. +Y direction)
# Rectangle's top edge runs from (-rect_length/2, +rect_width/2) to (+rect_length/2, +rect_width/2)
# Trapezium will be drawn above this edge

trap_base_y = rect_width / 2        # y-coordinate of rectangle's top edge
trap_top_y = trap_base_y + trap_height

# Trapezium points (clockwise):
# A: left base  (-rect_length/2, trap_base_y)
# B: right base (+rect_length/2, trap_base_y)
# C: right top  (+trap_top/2,   trap_top_y)
# D: left top   (-trap_top/2,   trap_top_y)
trapezium_pts = [
    (-rect_length/2, trap_base_y),    # A
    ( rect_length/2, trap_base_y),    # B
    ( trap_top/2,    trap_top_y),     # C
    (-trap_top/2,    trap_top_y)      # D
]

# Add the trapezium to the rectangle sketch
sketch = sketch.polyline(trapezium_pts).close()

# Extrude the combined profile
result = sketch.extrude(extrude_height)

# Export as STL
result.val().exportStl("MCTS.stl")