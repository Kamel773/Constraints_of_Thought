from cadquery import cq

def create_taut_bike_chain():
    # Define the diameters and radii of the circles
    large_diameter = 0.485133
    small_diameter = 0.157385
    large_radius = large_diameter / 2
    small_radius = small_diameter / 2
    total_length = 0.993343
    distance_between_circles = total_length - large_radius - small_radius
    
    # Create the two circles
    large_circle = cq.Workplane("XY").circle(large_radius)
    small_circle = cq.Workplane("XY").translate((distance_between_circles, 0)).circle(small_radius)
    
    # Connect the circles with two lines that are tangent to both circles
    shape = large_circle.union(small_circle)
    
    # Create the 3D object by extruding the shape
    width = 0.243343
    obj = shape.extrude((0, 0, width))
    
    return obj

# Create the object and save it as an STL file
result = create_taut_bike_chain().val().exportStl("CoT.stl")