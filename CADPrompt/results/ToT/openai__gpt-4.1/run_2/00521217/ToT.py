import cadquery as cq

# Dimensions
large_diameter = 0.059646
large_height = 0.750036
small_diameter = large_diameter / 2  # 0.029823
small_length = large_height * 5     # 3.75018

# Create the large cylinder
large_cyl = cq.Workplane("XY").circle(large_diameter/2).extrude(large_height)

# Create the small, longer cylinder at the bottom of the large cylinder
small_cyl = (
    cq.Workplane("XY")
    .circle(small_diameter/2)
    .extrude(-small_length)  # Extrude downward
)

# Combine the cylinders
result = large_cyl.union(small_cyl)

# Export as STL
result.val().exportStl("ToT.stl")