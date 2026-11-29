import cadquery as cq

# Trapezium dimensions
base = 0.3        # bottom length
_top = 0.225      # top length
height = 0.1875   # vertical height
length = 0.75     # extrusion length

# Calculate the half-widths for centering
base_half = base / 2
_top_half = _top / 2

# Define the four vertices of the isosceles trapezium, centered at (0,0)
p1 = (-base_half, -height/2)
p2 = (base_half, -height/2)
p3 = (_top_half, height/2)
p4 = (-_top_half, height/2)

# Create the sketch and extrude
result = (
    cq.Workplane("XY")
    .polyline([p1, p2, p3, p4, p1])
    .close()
    .extrude(length)
)

# Export the solid as STL
result.val().exportStl("CoT.stl")