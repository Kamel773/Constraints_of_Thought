import cadquery as cq

# Create a workplane
workplane = cq.Workplane("XY")

# Create the initial rectangle
result = workplane.rect(0.982759, 0.124138).extrude(0.827586)

# Create the first subtracted rectangle
subtracted_result1 = workplane.rect(0.444828, 0.124138).translate((0, -0.124138)).extrude(0.827586)

# Subtract the first rectangle from the initial rectangle
result = result.cut(subtracted_result1)

# Create the second subtracted rectangle
subtracted_result2 = workplane.rect(0.444828, 0.124138).translate((0.982759 - 0.444828, -0.124138)).extrude(0.827586)

# Subtract the second rectangle from the result
result = result.cut(subtracted_result2)

# Translate the result
result = result.translate((0, -0.062069, 0.077586))

# Export the result as an STL file
result.val().exportStl("CoV.stl")