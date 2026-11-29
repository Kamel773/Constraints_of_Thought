import cadquery as cq

# Parameters
diameter = 0.374906
height = 0.1875

# Circle parameters
circle_center = (diameter/2, diameter*2 - 0.187124)
circle_radius = diameter/2

# Polygon points
poly_p0 = (0, 0)
poly_p1 = (0, diameter)
poly_p2 = ((diameter*0.7) + 0.01883 - 0.0001, diameter)
polygon_pts = [poly_p0, poly_p1, poly_p2]

# Start a new Workplane, draw polygon and circle, then use union after extruding both solids
# Correct approach: build as 2D, extrude separately, then union
poly = (
    cq.Workplane("XY")
    .polyline(polygon_pts)
    .close()
    .extrude(height)
)
circ = (
    cq.Workplane("XY")
    .moveTo(*circle_center)
    .circle(circle_radius)
    .extrude(height)
)

result = poly.union(circ)

# Center the object vertically (move so Z=0 is at the middle)
result = result.translate((0, 0, -height/2))

# Export to STL
result.val().exportStl("CoT.stl")
