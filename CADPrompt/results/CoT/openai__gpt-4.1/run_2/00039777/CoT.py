import cadquery as cq

# Dimensions
length = 0.725228
height = 0.103604
x0, y0 = 0, 0
x1, y1 = length, 0
# Helper values for offsets
y_offset = length / 4 + 0.0155
x2, y2 = length + 0.207208, y_offset  # 0.932436, 0.196807
x3, y3 = length + 0.331532, length / 2  # 1.05676, 0.362614
x4, y4 = length + 0.207208, length - y_offset  # 0.932436, 0.528421
x5, y5 = length, length  # 0.725228, 0.725228
x6, y6 = 0, length  # 0, 0.725228

# List of points
pts = [
    (x0, y0),
    (x1, y1),
    (x2, y2),
    (x3, y3),
    (x4, y4),
    (x5, y5),
    (x6, y6)
]

# Create the 2D profile and extrude
result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(height)
    # Reorient: rotate so base is on XY and long direction is along X
    .translate((-length/2, -length/2, 0))
    # If desired, rotate here for orientation, e.g. rotate((1,0,0), 90)
)

# Export to STL
result.val().exportStl("CoT.stl")