from cadquery import cq

# Create a rectangular prism
result = cq.Workplane("XY").rect(1.5, 1.02857).extrude(0.17143)

# Create four small holes within the top face of the rectangle
result = (result
    .faces("+Z")  # Select the top face
    .hole(0.0478175, 0.17143)  # Create a hole with a diameter of 0.095635 units
    .translate((0.263507, 0.219429, 0))  # Position the hole close to one corner
)

result = (result
    .faces("+Z")  # Select the top face
    .hole(0.0478175, 0.17143)  # Create a hole with a diameter of 0.095635 units
    .translate((1.5 - 0.263507 - 0.095635/2, 0.219429, 0))  # Position the hole close to another corner
)

result = (result
    .faces("+Z")  # Select the top face
    .hole(0.0478175, 0.17143)  # Create a hole with a diameter of 0.095635 units
    .translate((0.263507, 1.02857 - 0.219429 - 0.095635/2, 0))  # Position the hole close to another corner
)

result = (result
    .faces("+Z")  # Select the top face
    .hole(0.0478175, 0.17143)  # Create a hole with a diameter of 0.095635 units
    .translate((1.5 - 0.263507 - 0.095635/2, 1.02857 - 0.219429 - 0.095635/2, 0))  # Position the hole close to the last corner
)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")