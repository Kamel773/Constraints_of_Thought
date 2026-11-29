import cadquery as cq

# Parameters
total_length = 0.875  # Length of rectangle (X)
total_width = 0.15    # Width of rectangle (Y)
height = 1.5          # Extrusion height
fillet_radius = 0.025  # Fillet radius for corners (must be much less than thickness and length)
hole_diameter = 0.3   # Diameter of holes
hole_padding = -0.063  # Padding to shift hole centers (chosen reasonable value)

# Create base rectangle sketch at origin
rect = (
    cq.Workplane('XY')
    .rect(total_length, total_width)
)

# Extrude the rectangle profile first (so we have a solid to fillet)
e = rect.extrude(height)

# Fillet two VERTICAL EDGES on the MIN X long edge (left)
# .edges() selects the vertical edges at min X and max X
# To fillet *corners* (vertices), first fillet the vertical edges
# But fillet radius must be less than half the rectangle's width/length/thickness
# We'll fillet all four vertical edges, or you can pick just min X:
# Here we select *all* vertical edges for consistent corner rounding
filleted = e.edges('|Z').fillet(fillet_radius)

# Find Y positions for the two corners on the left edge (min X): lower left and upper left
# For placement, we'll use the rectangle's bounding box
def get_corner_coords(obj):
    # Returns coords of: lower left, lower right, upper right, upper left
    bb = obj.val().BoundingBox()
    minX, minY, minZ = bb.xmin, bb.ymin, bb.zmin
    maxX, maxY, maxZ = bb.xmax, bb.ymax, bb.zmax
    return [
        (minX, minY),  # lower left
        (maxX, minY),  # lower right
        (maxX, maxY),  # upper right
        (minX, maxY)   # upper left
    ]

corners_2d = get_corner_coords(rect)  # On the sketch plane

# The filleted corners are (minX, minY) and (minX, maxY)
# Position holes near these corners with padding applied to both length (X) and width (Y)
hole_centers = [
    (corners_2d[0][0] + hole_padding, corners_2d[0][1] + hole_padding),  # near lower left
    (corners_2d[3][0] + hole_padding, corners_2d[3][1] - hole_padding)   # near upper left (Y padding flipped)
]

# Create holes through all
o = filleted
for (cx, cy) in hole_centers:
    o = o.faces('>Z').workplane().pushPoints([(cx, cy)]).hole(hole_diameter, height)

# Export as STL
o.val().exportStl("Const.stl")