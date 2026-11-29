import cadquery as cq

# Parameters
diameter = 0.374906
height = 0.1875
circle_center = (diameter/2, diameter*2 - 0.187124)
circle_radius = diameter/2
# Polygon points
poly_pts = [
    (0, 0),
    (0, diameter),
    ((diameter*0.7) + 0.01883 - 0.0001, diameter)
]

# Start a 2D sketch:
sketch = (
    cq.Workplane("XY")
    .moveTo(*circle_center)         # Move to the circle center
    .circle(circle_radius)          # Draw the circle
    .moveTo(*poly_pts[0])          # Move to start of polygon
    .polyline(poly_pts[1:])        # Draw the polygon
    .close()                       # Close the polygon
)

# Combine both wires into a single face before extruding
face = sketch.consolidateWires().toPending().extrude(height)

# Center the model vertically along Z
model = face.translate((0, 0, -height/2))

# Export as STL
model.val().exportStl("MCTS.stl")