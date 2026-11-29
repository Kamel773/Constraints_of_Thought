import cadquery as cq

# Given dimensions
height = 0.103604
length = 0.725228

y0 = 0
x0 = 0
x1 = length
# Calculate values used in the vertices
y2 = length/4 + 0.0155
y3 = length/2
y4 = length - y2

# Define the vertices as per the instructions
vertices = [
    (0, 0),                        # v0
    (length, 0),                   # v1
    (0.932436, y2),                # v2
    (1.05676, y3),                 # v3
    (0.932436, y4),                # v4
    (length, length),              # v5
    (0, length)                    # v6
]

# Create the 2D profile
poly = cq.Workplane("XY").polyline(vertices).close()

# Extrude to specified height
solid = poly.extrude(height)

# Translate and rotate for proper orientation (example: center on XY, face up)
# Move center to XY plane, rotate 90 deg about X to stand up
solid = solid.translate((-length/2, -length/2, 0)).rotate((0,0,0), (1,0,0), 90)

# Export STL
solid.val().exportStl("ToT.stl")