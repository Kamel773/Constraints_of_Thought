from cadquery import cq

# Create a new CAD query
result = cq.Workplane('XY').rect(0.25, 0.75).extrude(0.02)

# Draw two small circles on one end of the rectangle
cylinder1 = cq.Workplane('XY').moveTo(0.05, 0.35).circle(0.035).extrude(0.04)
cylinder2 = cq.Workplane('XY').moveTo(0.15, 0.35).circle(0.035).extrude(0.04)

# Combine the rectangle and the cylinders
result = result.union(cylinder1).union(cylinder2)

# Save the result as an STL file
result.val().exportStl("ToT.stl")