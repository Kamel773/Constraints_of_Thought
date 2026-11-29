import cadquery as cq

# Trapezoid dimensions
base_length = 1.49593
top_length = 0.910569
height = 0.382114
prism_width = 0.589754
x_shift = 0.026423

# Calculate the horizontal offset between top and base 
offset = (base_length - top_length) / 2

# Define the 2D points for the trapezoid (centered at origin before shift)
points = [
    (-base_length/2, -height/2),    # Bottom left
    (base_length/2, -height/2),     # Bottom right
    (top_length/2,  height/2),      # Top right
    (-top_length/2, height/2)       # Top left
]

# Shift all x coordinates by x_shift
points = [ (x + x_shift, y) for (x, y) in points ]

# Create the trapezoidal face and extrude
result = (
    cq.Workplane("XY")
      .polyline(points)
      .close()
      .extrude(prism_width)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")
