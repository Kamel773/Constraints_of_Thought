import cadquery as cq

# Step 1: Define base parameters for the heart: diameter and height.
diameter = 0.374906
height = 0.1875

# Step 2: Create the circle parameters
circle_center_x = diameter / 2
circle_center_y = diameter * 2 - 0.187124
circle_radius = diameter / 2

# Step 3: Define custom polygon points
polygon_points = [
    (0, 0),
    (0, diameter),
    ((diameter * 0.7) + 0.01883 - 0.0001, diameter)
]

# Step 4: Create individual solids, then combine
# Draw the polygon and extrude
poly_solid = (
    cq.Workplane("XY")
    .polyline(polygon_points).close()
    .extrude(height)
)
# Draw the circle and extrude
circle_solid = (
    cq.Workplane("XY")
    .moveTo(circle_center_x, circle_center_y)
    .circle(circle_radius)
    .extrude(height)
)
# Union the two solids
heart_solid = poly_solid.union(circle_solid)

# Step 5: Center the solid vertically about Z=0
heart_solid = heart_solid.translate((0, 0, -height/2))

# Export the result
heart_solid.val().exportStl("Const.stl")