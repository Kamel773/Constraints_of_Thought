import cadquery as cq

# Main rectangle dimensions
main_length = 1.1056    # X direction
main_width = 1.22951    # Y direction

# Side rectangle dimensions
side_length = 1.76342   # X direction (protruding from side)
side_width = 0.368852   # Y direction
side_height = side_width * 2  # As per description

# Extrusion depth
extrude_depth = 0.122951

# Start a 2D sketch
sketch = cq.Workplane("XY")

# Draw main rectangle (centered at origin)
sketch = sketch.rect(main_length, main_width)

# Calculate centers for side rectangles (left and right edges)
# Centered along Y=0
left_center_x = -main_length / 2 - side_length / 2
right_center_x = main_length / 2 + side_length / 2
center_y = 0

# Add left side rectangle
sketch = sketch.rect(side_length, side_height).moveTo(left_center_x, center_y)

# Add right side rectangle
sketch = sketch.rect(side_length, side_height).moveTo(right_center_x, center_y)

# Extrude the closed sketch
result = sketch.extrude(extrude_depth)

# Export as STL
result.val().exportStl("MCTS.stl")