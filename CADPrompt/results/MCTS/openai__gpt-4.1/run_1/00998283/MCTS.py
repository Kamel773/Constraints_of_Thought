import cadquery as cq

# Trapezium dimensions
base_length = 0.3        # Bottom base length
Top_length = 0.225       # Top base length
height = 0.1875          # Height of trapezium
extrude_length = 0.75    # Prism (extrusion) length

# Calculate horizontal offset for top base to center isosceles trapezium
base_left = -base_length / 2
base_right = base_length / 2
Top_left = -Top_length / 2
Top_right = Top_length / 2

# Define the 4 vertices of the trapezium, starting from bottom left and going CCW
points = [
    (base_left, -height / 2),      # Bottom left
    (base_right, -height / 2),     # Bottom right
    (Top_right, height / 2),       # Top right
    (Top_left, height / 2)         # Top left
]

# Create the 2D trapezium sketch centered on the XY plane
trapezium = (
    cq.Workplane("XY")
      .polyline(points)
      .close()
)

# Extrude the trapezium along the Z axis
prism = trapezium.extrude(extrude_length)

# Export as STL
prism.val().exportStl("MCTS.stl")