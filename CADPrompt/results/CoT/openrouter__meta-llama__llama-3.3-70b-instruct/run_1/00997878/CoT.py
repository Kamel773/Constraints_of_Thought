from cadquery import cq

# Create a new CadQuery object
result = cq.Workplane("XY").rect(0.448905, 0.75)

# Create two symmetrical rectangular holes within the rectangle
hole1 = result.faces("<Z").rect(0.328467, 0.229927).fillet(0.01).translate((0.104015/2 + 0.328467/2,0,0))
hole2 = result.faces("<Z").rect(0.328467, 0.229927).fillet(0.01).translate((-0.104015/2 - 0.328467/2,0,0))

# Subtract the holes from the rectangle
result = result.cut(hole1.val()).cut(hole2.val())

# Fillet the edges of the result
result = result.fillet(0.01)

# Extrude the sketch to a depth of 0.136861 units
result = result.extrude(0.136861)

# Save the output as an STL file
result.val().exportStl("CoT.stl")