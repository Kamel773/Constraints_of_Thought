import cadquery as cq

# Define constants
length = 0.725228
height = 0.103604

y_offset = length / 4 + 0.0155

y0 = 0
x0 = 0
x1 = length

y1 = y0
x2 = x1 + 0.207208  # 0.932436 - 0.725228

y2 = y_offset
x3 = x2 + 0.124324  # 1.05676 - 0.932436

y3 = length / 2
x4 = x2

y4 = length - y_offset
x5 = x1

y5 = length
x6 = x0

y6 = length

# List of vertices (xy plane)
pts = [
    (x0, y0),           # (0, 0)
    (x1, y1),           # (0.725228, 0)
    (x2, y2),           # (0.932436, 0.196807)
    (x3, y3),           # (1.05676, 0.362614)
    (x4, y4),           # (0.932436, 0.528421)
    (x5, y5),           # (0.725228, 0.725228)
    (x6, y6)            # (0, 0.725228)
]

# Create the pentagon-like profile
result = (
    cq.Workplane("XY")
      .polyline(pts)
      .close()
      .extrude(height)
)

# (Optional) Translate and rotate for orientation
# For example, center the object at origin, rotate if needed
# Here, let's center it at the XY origin
bbox = result.val().BoundingBox()
center_x = (bbox.xmax + bbox.xmin) / 2
center_y = (bbox.ymax + bbox.ymin) / 2
result = result.translate((-center_x, -center_y, 0))

# Export as STL
result.val().exportStl("CoT.stl")