import cadquery as cq

# Trapezium parameters
base_length = 0.495408  # bottom base
top_length = 0.148743   # top base
height = 0.233091
width = 0.744939        # extrusion width

# Calculate x coordinates for bottom and top
x0 = -base_length / 2
x1 = base_length / 2
x2 = top_length / 2
x3 = -top_length / 2
y0 = -height / 2
# Vertices: bottom left, bottom right, top right, top left
points = [
    (x0, y0),
    (x1, y0),
    (x2, y0 + height),
    (x3, y0 + height)
]

# Create the 2D trapezium and extrude
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(width, both=True)
)

# Export to STL
result.val().exportStl("ToT.stl")