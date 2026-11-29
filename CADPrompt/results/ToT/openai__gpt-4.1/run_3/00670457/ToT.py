import cadquery as cq

# Rectangle dimensions
length = 0.051687  # long edge
width = 0.120604  # short edge
extrude_height = 0.75

# Trapezium dimensions
# Base is the same as rectangle's short edge (width)
trapezium_base = width
# Let's choose a top width for isosceles trapezium, e.g. 0.06 units
trapezium_top = 0.06
# Trapezium height, e.g. 0.03 units
trapezium_height = 0.03

# Start with the rectangle in the XY plane, centered on origin
rect = (
    cq.Workplane("XY")
    .rect(length, width)
)

# The rectangle runs from (-length/2, -width/2) to (length/2, width/2)
# Place the trapezium so its base aligns with the positive Y edge of the rectangle
# We'll draw the trapezium centered at (0, width/2)
trapezium_pts = [
    (-trapezium_base/2, width/2),                      # left base
    ( trapezium_base/2, width/2),                      # right base
    ( trapezium_top/2, width/2 + trapezium_height),    # right top
    (-trapezium_top/2, width/2 + trapezium_height),    # left top
]

# Combine rectangle and trapezium sketches on the same workplane
sketch = (
    cq.Workplane("XY")
    .rect(length, width)
    .polyline(trapezium_pts + [trapezium_pts[0]]).close()
)

# Extrude the combined sketch
solid = sketch.extrude(extrude_height)

# Export to STL
solid.val().exportStl("ToT.stl")