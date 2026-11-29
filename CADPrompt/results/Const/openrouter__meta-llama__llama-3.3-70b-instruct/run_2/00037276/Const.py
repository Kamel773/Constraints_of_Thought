from cadquery import cq

# Step 1: Define the diameters of the large and small circles.
large_diameter = 0.485133
small_diameter = 0.157385

total_length = 0.993343

# Step 2: Calculate the radii of the large and small circles.
large_radius = large_diameter / 2
small_radius = small_diameter / 2

distance_between_circles = total_length - large_radius - small_radius

# Step 3-4: Position the circles at the calculated distance apart.
large_circle = cq.Workplane("XY").circle(large_radius).extrude(0.01)
small_circle = (cq.Workplane("XY")
                     .circle(small_radius)
                     .extrude(0.01)
                     .translate((distance_between_circles, 0, 0)))

# Step 5: Create two lines tangent to both circles to form a closed shape.
points = [(0, large_radius, 0), (distance_between_circles, small_radius, 0),
           (distance_between_circles, -small_radius, 0), (0, -large_radius, 0)]
wire = cq.Workplane("XY").polyline(points).close()

# Step 6: Extrude the closed shape by a specified width to create the 3D object.
extended_width = 0.243343
result = wire.extrude(extended_width)

result.val().exportStl("Const.stl")