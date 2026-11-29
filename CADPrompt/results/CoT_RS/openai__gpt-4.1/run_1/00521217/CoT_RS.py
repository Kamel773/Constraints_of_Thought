import cadquery as cq

# Dimensions
large_diameter = 0.059646
large_height = 0.750036
small_diameter = large_diameter / 2  # 0.029823
small_length = large_height * 5     # 3.75018

# Create the large cylinder
large_cyl = cq.Workplane("XY").circle(large_diameter / 2).extrude(large_height)

# Create the small, longer cylinder on the bottom of the first cylinder
# Place its base at the bottom face of the large cylinder (i.e., z=0)
small_cyl = (
    cq.Workplane("XY")
    .circle(small_diameter / 2)
    .extrude(small_length)
    .translate((0, 0, -small_length))  # Move it so its top face aligns with large cylinder's bottom
)

# Combine the two cylinders
result = large_cyl.union(small_cyl)

# Export as STL
result.val().exportStl("CoT_RS.stl")
