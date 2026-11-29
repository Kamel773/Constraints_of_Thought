import cadquery as cq
# Parameters
cyl_diameter = 0.95
cyl_height = 0.475
rect_width = 0.76
rect_length = 0.7
rect_extrude = 0.2375
# Create cylinder
cylinder = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)
# Create rectangle on top face, centered
rectangle = (
    cylinder.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(rect_width, rect_length, centered=True)
    .extrude(rect_extrude)
)
# Union the rectangle with the cylinder
result = cylinder.union(rectangle)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
