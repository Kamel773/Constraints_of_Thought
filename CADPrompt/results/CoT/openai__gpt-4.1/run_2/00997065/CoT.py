import cadquery as cq

# Main square dimensions
square_length = 1.1056
square_width = 1.22951

# Rectangle dimensions
rect_length = 1.76342
rect_width = 0.368852
rect_height = 2 * rect_width  # = 0.737704

# Extrude depth
extrude_depth = 0.122951

# Create a new sketch
sketch = (
    cq.Workplane("XY")
    # Draw main rectangle (square)
    .rect(square_length, square_width)
    # Left side rectangle
    .workplane(offset=0).center(-square_length/2, 0).rect(rect_width, rect_height, centered=True)
    # Right side rectangle
    .workplane(offset=0).center(square_length/2, 0).rect(rect_width, rect_height, centered=True)
)

# Extrude the closed sketch
result = sketch.extrude(extrude_depth)

# Export as STL
result.val().exportStl("CoT.stl")
