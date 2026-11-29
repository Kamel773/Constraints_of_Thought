import cadquery as cq

# Trapezium dimensions
base_length = 0.3        # bottom base length
top_length = 0.225       # top base length
trapezium_height = 0.1875 # height of the trapezium
extrude_length = 0.75    # extrusion length (prism length)

# Calculate horizontal offsets
dx = (base_length - top_length) / 2

# Define the 2D points of the isosceles trapezium, centered on (0, 0)
# Bottom base centered at y = -trapezium_height/2
# Top base centered at y = +trapezium_height/2
p1 = (-base_length/2, -trapezium_height/2)    # bottom left
p2 = (base_length/2, -trapezium_height/2)     # bottom right
p3 = (top_length/2, trapezium_height/2)       # top right
p4 = (-top_length/2, trapezium_height/2)      # top left

# Create the trapezium sketch and extrude
trapezoidal_prism = (
    cq.Workplane("XY")
    .polyline([p1, p2, p3, p4, p1])
    .close()
    .extrude(extrude_length)
)

# Export to STL
trapezoidal_prism.val().exportStl("CoT_RS.stl")