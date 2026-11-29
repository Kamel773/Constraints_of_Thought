import cadquery as cq

# Dimensions
height = 0.103604
length = 0.725228
quarter = length / 4
half = length / 2
small_offset = 0.0155

y0 = 0
x0 = 0
y1 = 0
y2 = quarter + small_offset
x2 = 0.932436
y3 = half
x3 = 1.05676
y4 = length - (quarter + small_offset)
x4 = 0.932436
y5 = length
x5 = length
x6 = 0
y6 = length

# List of vertices in order
defined_pts = [
    (x0, y0),                    # (0, 0)
    (x5, y1),                    # (0.725228, 0)
    (x2, y2),                    # (0.932436, 0.196807 + 0.0155)
    (x3, y3),                    # (1.05676, 0.362614)
    (x4, y4),                    # (0.932436, 0.528421)
    (x5, y5),                    # (0.725228, 0.725228)
    (x6, y6)                     # (0, 0.725228)
]

# Create 2D pentagon-like profile
pent_profile = (
    cq.Workplane("XY")
    .polyline(defined_pts)
    .close()
)

# Extrude
pent_solid = pent_profile.extrude(height)

# Translate so bottom is at Z=0, and rotate for typical orientation (if desired)
# For example, rotate 90 deg about X axis to stand up, and center on (0,0,0)
pent_solid = (
    pent_solid
    .translate((0, 0, 0))
    .rotate((0, 0, 0), (1, 0, 0), 0)  # no rotation; adjust if you want
)

# Export STL
pent_solid.val().exportStl("ToT.stl")