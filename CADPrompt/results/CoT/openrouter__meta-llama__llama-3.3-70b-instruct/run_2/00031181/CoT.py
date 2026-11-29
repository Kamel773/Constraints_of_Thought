from cadquery import cq

# Create a workplane at the origin
workplane = cq.Workplane("XY").center(0, 0)

# Create a rectangular prism with given dimensions
dimensions = (0.61135, 0.36026, 0.33843)
obj = workplane.rect(dimensions[0], dimensions[1]).extrude(dimensions[2])

# Save the object as an STL file
cot = obj.val()
cot.exportStl("CoT.stl")