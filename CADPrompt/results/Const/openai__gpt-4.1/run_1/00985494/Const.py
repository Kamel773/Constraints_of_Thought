import cadquery as cq

# Step 1: Define parameters
base_length = 0.495408
top_length = 0.148743
trapezium_height = 0.233091
prism_width = 0.744939

# Step 1: Calculate half dimensions for centering
base_half = base_length / 2
top_half = top_length / 2
height_half = trapezium_height / 2

# Step 1: Compute vertices (centered at origin in XY plane)
# Bottom base at Y = -height_half, Top base at Y = +height_half
vertices = [
    (-base_half, -height_half),  # Bottom left
    (base_half, -height_half),   # Bottom right
    (top_half, height_half),     # Top right
    (-top_half, height_half)     # Top left
]

# Step 2: Create the 2D trapezium profile on the XY plane
trapezium_wire = (
    cq.Workplane("XY")
    .polyline(vertices)
    .close()
)

# Step 3: Extrude symmetrically along Z axis to create the prism
trapezium_prism = trapezium_wire.extrude(prism_width, both=True)

# Export the solid to STL
trapezium_prism.val().exportStl("Const.stl")