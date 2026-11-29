from cadquery import cq

# Create a circular sketch with a specified radius.
radius = 0.75
height = 0.20923

# Create a CadQuery object
result = (cq.Workplane("XY").circle(radius).extrude(height))

# Export the result as an STL file
result.val().exportStl("Const.stl")