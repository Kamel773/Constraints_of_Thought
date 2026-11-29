import cadquery as cq

# Dimensions
base_diameter = 0.38527
base_height = 0.256849
upper_diameter = 0.256849
upper_height = 0.493151

# Create the base cylinder
result = cq.Workplane("XY").circle(base_diameter/2).extrude(base_height)

# Create the upper cylinder, attached to the center of the base cylinder's top
result = result.faces("<Z").workplane(centerOption="CenterOfBoundBox").circle(upper_diameter/2).extrude(upper_height)

# Export the result to STL
result.val().exportStl("ToT.stl")