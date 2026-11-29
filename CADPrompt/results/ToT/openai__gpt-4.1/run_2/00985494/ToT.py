import cadquery as cq

# Dimensions
top_length = 0.148743
base_length = 0.495408
trapezium_height = 0.233091
prism_width = 0.744939

# Calculate half-widths
base_half = base_length / 2
Top_half = top_length / 2
h = trapezium_height / 2

# Trapezium vertices centered at (0,0)
points = [
    (-base_half, -h),
    (base_half, -h),
    (Top_half, h),
    (-Top_half, h)
]

# Create the trapezium and extrude
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(prism_width, both=True)
)

result.val().exportStl("ToT.stl")