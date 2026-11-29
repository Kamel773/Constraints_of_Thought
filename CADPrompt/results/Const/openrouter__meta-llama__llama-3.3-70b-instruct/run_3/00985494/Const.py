from cadquery import cq

# Define the dimensions of the trapezium base
base_length = 0.495408
base_height = 0.233091
top_length = 0.148743
prism_width = 0.744939

# Create a trapezium base with the given dimensions
def create_trapezium_base(width, top_width, height):
    p1 = (0, height/2)
    p2 = (width, height/2)
    p3 = (top_width, -height/2)
    p4 = (0, -height/2)
    return [p1, p2, p3, p4]

trapezium_base = create_trapezium_base(base_length, top_length, base_height)

# Center the trapezium base
def center(shape):
    return [(x - (base_length/2 + top_length/2)/2, y) for x, y in shape]

centered_trapezium_base = center(trapezium_base)

# Extrude the trapezium base to form the prism
result = cq.Workplane('XY').polyline(centered_trapezium_base).close().extrude(prism_width)

# Save the result as an STL file
result.val().exportStl("Const.stl")