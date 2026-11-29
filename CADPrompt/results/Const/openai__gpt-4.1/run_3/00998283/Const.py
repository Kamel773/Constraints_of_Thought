import cadquery as cq

# Parameters
base_length = 0.3
top_length = 0.225
trapezium_height = 0.1875
extrude_length = 0.75

# Calculate coordinates of isosceles trapezium, centered at origin in XY plane
# Vertices (in counter-clockwise order):
# Bottom base: y = -trapezium_height/2, from -base_length/2 to +base_length/2
# Top base:    y = +trapezium_height/2, from -top_length/2 to +top_length/2
bl = base_length
tl = top_length
h = trapezium_height

points = [
    (-bl/2, -h/2),  # Bottom left
    ( bl/2, -h/2),  # Bottom right
    ( tl/2,  h/2),  # Top right
    (-tl/2,  h/2)   # Top left
]

# Create 2D sketch on XY plane
trapezium_sketch = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# Extrude along Z-axis
tprism = trapezium_sketch.extrude(extrude_length)

# Export as STL
tprism.val().exportStl("Const.stl")