import cadquery as cq

# Step 1: Define parameters
DIAMETER = 0.374906
HEIGHT = 0.1875

# Step 2: Define the circle (one lobe of the heart)
circle_center = (DIAMETER / 2, DIAMETER * 2 - 0.187124)
circle_radius = DIAMETER / 2

# Step 3: Define the polygon (lower left side and tip of heart)
polygon_points = [
    (0, 0),
    (0, DIAMETER),
    ((DIAMETER * 0.7) + 0.01883 - 0.0001, DIAMETER)
]

# Step 4: Build the 2D heart profile
heart_2d = (
    cq.Workplane("XY")
    .polyline(polygon_points)
    .close()
    .add(
        cq.Workplane("XY").moveTo(*circle_center).circle(circle_radius)
    )
    .combine()  # Boolean union
)

# Step 5: Extrude the 2D profile to a 3D solid
heart_solid = heart_2d.extrude(HEIGHT)

# Step 6: Center the object vertically about Z=0
centered_heart = heart_solid.translate((0, 0, -HEIGHT / 2))

# Export to STL
centered_heart.val().exportStl("Const.stl")