import cadquery as cq

# Trapezium parameters
base = 0.3        # bottom length
_top = 0.225      # top length
height = 0.1875   # height
length = 0.75     # extrusion length

# Calculate x-positions for the four points, centering at origin
x0 = -base/2      # bottom left
x1 = base/2       # bottom right
x2 = _top/2       # top right
x3 = -_top/2      # top left
y0 = -height/2    # bottom
y1 = height/2     # top

# Create the trapezium sketch on the XY plane
trapezium = (
    cq.Workplane("XY")
    .polyline([
        (x0, y0),   # bottom left
        (x1, y0),   # bottom right
        (x2, y1),   # top right
        (x3, y1),   # top left
        (x0, y0)    # close
    ])
    .close()
    .extrude(length)
)

# Export as STL
trapezium.val().exportStl("ToT.stl")