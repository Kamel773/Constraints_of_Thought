from cadquery import cq

cq = cq
# Create a workplane to work on
workplane = cq.Workplane("XY")

# Create the cylinder
cylinder = (
    workplane
    .circle(0.749023 / 2).extrude(0.6)
)

# Create the hole
hole = (
    workplane
    .circle(0.374063 / 2).extrude(0.6)
)

# Cut the hole from the cylinder
result = cylinder.cut(hole)

# Create the channel
channel = (
    workplane
    .rect(0.188827, 0.749023 / 2, centered=False)
    .extrude(-0.6)
    .translate((0.749023 / 2 + 0.142454, 0, 0))
)

# Attach the channel to the cylinder
final_result = result.union(channel)

# Save the result as an STL file
final_result.val().exportStl("ToT.stl")