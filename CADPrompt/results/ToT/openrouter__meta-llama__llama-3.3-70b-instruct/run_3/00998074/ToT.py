from cadquery import cq

# Create a new CAD query
result = cq.Workplane('XY').circle(0.179218, forConstruction=False)

# Sketch a long thin rectangle at the edge of the circle
result = result.rect(0.592709, 0.192347, forConstruction=False).translate((0, -0.358436/2 + 0.02193))

# Add a small circular hole near the top edge of the rectangle
result = result.circle(0.0261835, forConstruction=False).translate((0.048552, 7*0.592709/2 - 0.048552))

# Create a closed area that can be extruded
result = result.extrude(0.029536)

# Export the 3D object as an STL file
result.val().exportStl("ToT.stl")