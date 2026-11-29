import cadquery as cq

# Dimensions
rect_length = 0.051687  # Short edge
rect_width = 0.120604   # Long edge
extrude_height = 0.75

# Trapezium dimensions
trap_base = rect_length  # base (attached to rectangle)
trap_top = 0.025         # Choose a top length, must be < base for isosceles shape
trap_height = 0.025      # Some reasonable height for the trapezium

# Start a new 2D sketch
sketch = cq.Workplane("XY")

# Draw the rectangle, bottom left at (0,0)
sketch = sketch.moveTo(0, 0).rect(rect_length, rect_width, centered=False)

# Coordinates for the short top edge (where trapezium will attach)
# Rectangle corners: (0,0), (rect_length,0), (rect_length,rect_width), (0,rect_width)
trap_base_left = (0, rect_width)
trap_base_right = (rect_length, rect_width)

# Trapezium top points (centered above base)
top_dx = (trap_base - trap_top)/2
trap_top_left = (trap_base_left[0] + top_dx, rect_width + trap_height)
trap_top_right = (trap_base_right[0] - top_dx, rect_width + trap_height)

# Draw the trapezium by lines
sketch = (
    sketch.moveTo(*trap_base_left)
    .lineTo(*trap_base_right)
    .lineTo(*trap_top_right)
    .lineTo(*trap_top_left)
    .close()
)

# Extrude the combined profile
result = sketch.extrude(extrude_height)

# Export to STL
result.val().exportStl("Const.stl")