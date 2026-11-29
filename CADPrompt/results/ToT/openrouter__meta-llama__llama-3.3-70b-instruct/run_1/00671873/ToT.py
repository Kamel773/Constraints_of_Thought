from cadquery import cq

# Create a new CAD query
result = cq.Workplane("XY").rect(0.75, 0.658737).extrude(0.284211)

# Create the second step
second_step = (cq.Workplane("XY")
                  .rect(0.347368, 0.658737)
                  .extrude(0.135789)
                  .translate((0.201316, 0, 0.284211)))

# Combine the two steps
result = result.union(second_step)

# Export the result as an STL file
result.val().exportStl("ToT.stl")