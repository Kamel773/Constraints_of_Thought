from cadquery import cq

# Create a rectangular prism
result = cq.Workplane("XY").rect(1.5, 1.02857).extrude(0.17143)

# Create four small holes within the top face of the rectangle
result = (result
    .faces(">Z").workplane()
    .center(0.75, 0.514285)
    .hole(0.0478175)
    .center(0.75, -0.514285)
    .hole(0.0478175)
    .center(-0.75, 0.514285)
    .hole(0.0478175)
    .center(-0.75, -0.514285)
    .hole(0.0478175)
)

# Save the output as an STL file
result.val().exportStl("CoT.stl")