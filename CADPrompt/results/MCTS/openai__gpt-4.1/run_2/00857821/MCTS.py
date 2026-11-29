import cadquery as cq

# Parameters
diameter = 0.374906
height = 0.1875

# Circle parameters
circle_center = (diameter/2, diameter*2 - 0.187124)
circle_radius = diameter/2

# Polygon points
poly_pts = [
    (0, 0),
    (0, diameter),
    ((diameter*0.7) + 0.01883 - 0.0001, diameter)
]

# Start a new workplane
wp = cq.Workplane("XY")

# Draw the polygon and close it
sketch = wp.polyline(poly_pts).close()

# Add the circle as a separate wire
sketch = sketch.moveTo(*circle_center).circle(circle_radius)

# Extrude the combined 2D shape
solid = sketch.extrude(height)

# Center the object vertically (translate in Z by -height/2)
solid = solid.translate((0, 0, -height/2))

# Export as STL
solid.val().exportStl("MCTS.stl")