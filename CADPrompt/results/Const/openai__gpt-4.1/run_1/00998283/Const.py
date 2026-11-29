import cadquery as cq

# Step 1: Define parameters for the trapezium
base_length = 0.3
base_y = 0.0  # Base centered at y=0

top_length = 0.225
height = 0.1875
top_y = base_y + height  # Top edge at y=0.1875

# Step 4: Calculate x-coordinates of the base and top vertices (symmetric about X=0)
left_base_x = -base_length / 2  # -0.15
right_base_x = base_length / 2  # +0.15
left_top_x = -top_length / 2    # -0.1125
right_top_x = top_length / 2    # +0.1125

# Step 5: Define vertices in order (counterclockwise)
vertices = [
    (left_base_x, base_y),    # Left base
    (right_base_x, base_y),   # Right base
    (right_top_x, top_y),     # Right top
    (left_top_x, top_y)       # Left top
]

# Step 5: Create the 2D trapezium sketch in the XY plane
trapezium_sketch = (
    cq.Workplane("XY")
    .polyline(vertices)
    .close()
)

# Step 6: Extrude the trapezium along the Z-axis, centered
extrude_distance = 0.75
prism = trapezium_sketch.extrude(extrude_distance, both=True)

# Export as STL
prism.val().exportStl("Const.stl")