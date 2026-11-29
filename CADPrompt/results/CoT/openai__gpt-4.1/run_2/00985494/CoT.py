import cadquery as cq

# Trapezium base dimensions
base_length = 0.495408   # bottom length
top_length = 0.148743    # top length
height = 0.233091        # height of trapezium
extrude_width = 0.744939 # prism extrusion width

# Calculate x-offset for centering the base and top
# The bottom edge will go from -base_length/2 to +base_length/2 at y = -height/2
# The top edge will go from -top_length/2 to +top_length/2 at y = +height/2

points = [
    (-base_length/2, -height/2),   # Bottom left
    (base_length/2, -height/2),    # Bottom right
    (top_length/2, height/2),      # Top right
    (-top_length/2, height/2)      # Top left
]

# Build the trapezium profile and extrude
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(extrude_width, both=True)
)

result.val().exportStl("CoT.stl")
