import cadquery as cq

# Trapezium dimensions
base_length = 0.495408      # bottom length
top_length = 0.148743       # top length
trap_height = 0.233091     # vertical height
prism_width = 0.744939     # extrusion width

# Calculate x offsets for vertices (centered at origin)
half_base = base_length / 2
half_top = top_length / 2
half_height = trap_height / 2

# Vertices of the trapezium (centered at origin)
# Bottom edge at y = -half_height, top edge at y = +half_height
points = [
    (-half_base, -half_height),  # Bottom left
    ( half_base, -half_height),  # Bottom right
    ( half_top,  half_height),   # Top right
    (-half_top,  half_height)    # Top left
]

# Create the 2D trapezium sketch
sketch = cq.Workplane("XY").polyline(points).close()

# Extrude symmetrically along Z to create the prism
result = sketch.extrude(prism_width, both=True)

# The prism is centered at the origin due to symmetric extrude and centered sketch
# Export as STL
result.val().exportStl("MCTS.stl")