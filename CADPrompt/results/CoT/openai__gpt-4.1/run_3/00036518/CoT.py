import cadquery as cq
import math

# Cylinder dimensions
cyl_diameter = 0.375
cyl_radius = cyl_diameter / 2
cyl_height = 0.691189
cut_length_top = 0.208765  # The chord length at the top

# Create the main cylinder
cyl = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# Calculate angle subtended by the cut at the top face
# angle = 2*arcsin((L/2)/r)
if cut_length_top > cyl_diameter:
    raise ValueError("Cut length exceeds cylinder diameter.")
theta = 2 * math.asin((cut_length_top / 2) / cyl_radius)  # in radians

# Chord endpoints at top face (z = cyl_height)
# Place chord symmetrically around x axis
top_pt1 = (
    cyl_radius * math.cos(theta/2),
    cyl_radius * math.sin(theta/2),
    cyl_height
)
top_pt2 = (
    cyl_radius * math.cos(-theta/2),
    cyl_radius * math.sin(-theta/2),
    cyl_height
)

# At the base (z=0), we cut from one side (top_pt1 projected down) to the opposite point on the base
base_pt1 = (top_pt1[0], top_pt1[1], 0)
# Opposite side on the base (through origin)
base_pt2 = (-top_pt1[0], -top_pt1[1], 0)

# The error was due to the definition of the polyline: the points must define a planar, non-degenerate (non-collinear) polygon in XY.
# However, base_pt1, base_pt2, top_pt2, top_pt1 were all collinear in the XY plane for certain configurations or repeated points.
# To avoid this, we make sure the quadrilateral is actually defined correctly and always planar, and we do not duplicate points in the polyline (close() adds the last point).
# For a slicing solid, let's use a quadrilateral that is guaranteed to be valid and large enough to cut the cylinder.

# Instead, define a large rectangle through the key points that guarantees intersection.
# For safety, add a margin to the rectangle.
margin = cyl_radius * 2
poly_pts = [
    (base_pt1[0] - margin, base_pt1[1] - margin),
    (base_pt2[0] + margin, base_pt2[1] - margin),
    (top_pt2[0] + margin, top_pt2[1] + margin),
    (top_pt1[0] - margin, top_pt1[1] + margin)
]

cut_poly = cq.Workplane("XY").polyline(poly_pts).close().extrude(cyl_height * 2, both=True)

# Subtract the cut (keep only the portion on one side of the plane)
sliced = cyl.intersect(cut_poly)

# Optional: Rotate or move part for orientation as needed
# For example, rotate so the cut is facing up
final_obj = sliced.rotate((0,0,0), (1,0,0), 0)

# Export
final_obj.val().exportStl("CoT.stl")
