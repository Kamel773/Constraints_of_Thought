import cadquery as cq

# Define parameters
outer_diameter = 1.5
height = 0.09494
hole_diameter = 0.93038

# Create the outer cylinder
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(height)
    # Cut the central hole
    .faces('>Z').workplane(centerOption='CenterOfBoundBox')
    .hole(hole_diameter, height)
)

# Export the result as STL
result.val().exportStl("ToT.stl")