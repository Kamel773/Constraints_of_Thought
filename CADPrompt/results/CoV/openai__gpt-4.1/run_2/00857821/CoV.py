import cadquery as cq

diameter = 0.374906
height = 0.1875
circle_center = (diameter/2, diameter*2 - 0.187124)
circle_radius = diameter/2
poly_pt1 = (0, 0)
poly_pt2 = (0, diameter)
poly_pt3 = ((diameter * 0.7) + 0.01883 - 0.0001, diameter)

# Create the polygon as a closed 2D shape
wp = (
    cq.Workplane('XY')
    .polyline([poly_pt1, poly_pt2, poly_pt3, poly_pt1])
    .close()
)
# Add the circle to the same workplane
wp = wp.center(circle_center[0], circle_center[1]).circle(circle_radius)
# Extrude both profiles at once (cq will treat them as a compound profile)
result = wp.extrude(height)
# Center the extrusion
result = result.translate((0, 0, -height/2))
# Export as STL
result.val().exportStl('CoV.stl')