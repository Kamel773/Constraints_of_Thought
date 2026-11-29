import cadquery as cq

# Dimensions as per the request
base_length = 0.495408   # length of the bottom (y = -h/2)
top_length = 0.148743    # length of the top (y = +h/2)
height = 0.233091        # vertical distance between base and top
width = 0.744939         # extrusion width

# Centered at origin (the trapezium in XY, prism extruded along Z)
h2 = height / 2.0
base_x = base_length / 2.0
top_x = top_length / 2.0

# Trapezium points, counterclockwise
points = [
    (-base_x, -h2),   # bottom left
    (base_x, -h2),    # bottom right
    (top_x, h2),      # top right
    (-top_x, h2)      # top left
]

# Create the prism centered at the origin, extruded along Z by 'width'
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(width, both=True)
)

result.val().exportStl('MCTS_with_Const.stl')
