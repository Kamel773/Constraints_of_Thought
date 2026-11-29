import cadquery as cq

# Parameters
diameter = 0.374906
height = 0.1875

# Circle parameters
circle_center = (diameter/2, diameter*2 - 0.187124)
circle_radius = diameter/2

# Polygon points
poly_pt1 = (0, 0)
poly_pt2 = (0, diameter)
poly_pt3 = ((diameter * 0.7) + 0.01883 - 0.0001, diameter)

# Make the 2D heart shape
heart_2d = (
    cq.Workplane("XY")
    .moveTo(*circle_center).circle(circle_radius)
    .moveTo(0,0)
    .polyline([poly_pt1, poly_pt2, poly_pt3])
    .close()
    .combine() # Union the shapes
)

# Extrude to 3D
heart_3d = heart_2d.extrude(height)

# Center the heart vertically
heart_3d = heart_3d.translate((0, 0, -height/2))

# Export as STL
heart_3d.val().exportStl("ToT.stl")