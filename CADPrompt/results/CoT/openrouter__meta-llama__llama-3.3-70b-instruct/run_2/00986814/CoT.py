from cadquery import cq

# Create a sketch of the rectangle and extrude it to the specified height
base = cq.Workplane('XY').rect(0.25, 0.75).extrude(0.02)

# Draw two small circles on one end of the rectangle
cylinders = (
    cq.Workplane('XY').moveTo(0.1, 0.35).circle(0.035).extrude(0.04) +
    cq.Workplane('XY').moveTo(0.1, 0.4).circle(0.035).extrude(0.04)
)

# Combine the base and cylinders into a single object
obj = base.union(cylinders)

# Save the object as an STL file
obj.val().exportStl("CoT.stl")