import cadquery as cq

# Step 1: Define key parameters
diameter = 0.374906
height = 0.1875

# Step 2: Create a single 2D sketch of the heart's cross-section
# Combine the circle and polygon into a single closed 2D profile before extrusion

circle_center_x = diameter / 2
circle_center_y = diameter * 2 - 0.187124
circle_radius = diameter / 2

# Start a sketch at the left vertex of the polygon
heart2d = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .polyline([
        (0, diameter),
        ((diameter * 0.7) + 0.01883 - 0.0001, diameter)
    ])
    # Now connect this to the base circle
    .threePointArc(
        ((diameter/2)+(circle_radius), circle_center_y),
        (diameter, diameter)
    )
    .threePointArc(
        (circle_center_x, circle_center_y + circle_radius),
        (0, diameter)
    )
    .close()
)

# Step 5: Extrude the 2D heart profile
heart3d = heart2d.extrude(height)

# Step 6: Translate heart to center it vertically about Z=0
heart3d = heart3d.translate((0, 0, -height/2))

# Export to STL
heart3d.val().exportStl("Const.stl")