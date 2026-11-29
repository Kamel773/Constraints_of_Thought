import cadquery as cq

# Trapezium dimensions
base_length = 0.495408
# Top length (parallel to base)
top_length = 0.148743
# Height (distance between base and top)
height = 0.233091
# Prism extrusion width
width = 0.744939

# Calculate x-coordinates for vertices (centered at origin)
# The base and top are parallel to the x-axis
x0 = -base_length / 2
x1 = base_length / 2
x2 = top_length / 2
x3 = -top_length / 2
# y-coordinates (base at -height/2, top at +height/2)
y_base = -height / 2
y_top = height / 2

# Vertices of the trapezium in 2D (ordered)
pts = [
    (x0, y_base),  # left base
    (x1, y_base),  # right base
    (x2, y_top),   # right top
    (x3, y_top)    # left top
]

# Create the trapezium and extrude
result = (
    cq.Workplane("XY")
      .polyline(pts)
      .close()
      .extrude(width, both=True)
)

# Export to STL
result.val().exportStl("ToT.stl")