
from cadquery import cq

# Define the larger rectangle
door = (
    cq.Workplane('XY')
    .rect(0.416808, 0.033235)
    .extrude(0.75)
)

# Define the smaller rectangle
hinge = (
    cq.Workplane('YZ')
    .rect(0.211685, 0.065736)
    .extrude(0.411987)
    .translate((0, 0.033235 / 2 - 0.065736 / 2, 0.75 - 0.411987 - 0.0065309))
)

# Combine the two rectangles
result = door.union(hinge)

# Save the result to an STL file
result.val().exportStl('CoT_RS.stl')
