import cadquery as cq

# Trapezium dimensions
base = 0.3           # bottom length
_top = 0.225         # top length
height = 0.1875      # vertical height
length = 0.75        # extrusion length

# Calculate x offsets to center the trapezium on X axis
base_left = -base/2
base_right = base/2
_top_left = -_top/2
_top_right = _top/2

# Y positions (height direction)
y_bottom = -height/2
# Top edge is at +height/2
y_top = height/2

# Vertices of the isosceles trapezium (ordered for a wire)
pts = [
    (base_left, y_bottom),   # bottom left
    (base_right, y_bottom),  # bottom right
    (_top_right, y_top),     # top right
    (_top_left, y_top)       # top left
]

# Create the sketch and extrude
result = (
    cq.Workplane("XY")
      .polyline(pts)
      .close()
      .extrude(length)
)

# Export to STL
result.val().exportStl("ToT.stl")