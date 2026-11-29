from cadquery import cq

# Create a circular sketch with a specified radius.
def create_circular_sketch(radius):
    # Create a workplane
    workplane = cq.Workplane("XY").circle(radius).extrude(0.20923)
    return workplane

# Define the radius and height constraints
radius = 0.75
height = 0.20923

# Combine the radius and height constraints to define the 3D model.
result = create_circular_sketch(radius)

# Export the result as an STL file
result.val().exportStl("Const.stl")