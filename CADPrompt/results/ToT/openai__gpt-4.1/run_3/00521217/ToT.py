import cadquery as cq

# Dimensions
main_diameter = 0.059646
main_height = 0.750036
small_diameter = main_diameter / 2  # 0.029823
small_length = main_height * 5     # 3.75018

# Create the main (large) cylinder
main_cyl = cq.Workplane("XY").circle(main_diameter / 2).extrude(main_height)

# Create the smaller, longer cylinder on the bottom
small_cyl = (
    cq.Workplane("XY")
    .circle(small_diameter / 2)
    .extrude(small_length)
    .translate((0, 0, -small_length))
)

# Combine the two cylinders
result = main_cyl.union(small_cyl)

# Export the result as STL
result.val().exportStl("ToT.stl")