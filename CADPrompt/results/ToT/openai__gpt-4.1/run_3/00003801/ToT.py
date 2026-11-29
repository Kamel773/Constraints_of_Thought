import cadquery as cq

# Parameters
height = 0.09494
outer_diameter = 1.5
hole_diameter = 0.93038

# Create the outer cylinder
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(height)
    # Cut central hole
    .faces("<Z").workplane()
    .hole(hole_diameter, height)
)

# Export to STL
result.val().exportStl("ToT.stl")