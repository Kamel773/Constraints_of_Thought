import cadquery as cq

# Trapezium dimensions
base_length = 0.3       # Bottom base of trapezium
top_length = 0.225      # Top base of trapezium
height = 0.1875         # Height of the trapezium
extrude_length = 0.75   # Length to extrude (prism length)

# Calculate y positions (vertical, height direction)
y_base = -height / 2    # Bottom base at y = -height/2
y_top = height / 2      # Top base at y = +height/2

# Calculate x start/end for base and top so the trapezium is centered horizontally
x_base_left = -base_length / 2
x_base_right = base_length / 2
x_top_left = -top_length / 2
x_top_right = top_length / 2

# Define the sketch points for the isosceles trapezium (clockwise)
trapezium_pts = [
    (x_base_left, y_base),     # Bottom left
    (x_base_right, y_base),    # Bottom right
    (x_top_right, y_top),      # Top right
    (x_top_left, y_top)        # Top left
]

# Build the model
result = (
    cq.Workplane("XY")
    .polyline(trapezium_pts)
    .close()
    .extrude(extrude_length, both=False)  # Extrude in +Z direction
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
