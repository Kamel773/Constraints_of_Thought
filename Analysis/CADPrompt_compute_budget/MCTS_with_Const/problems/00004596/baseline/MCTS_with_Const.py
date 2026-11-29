import cadquery as cq
# Create a horizontal (along X axis) outer cylinder
outer_diameter = 0.75
length = 1.5
inner_diameter = 0.3125
result = cq.Workplane("YZ").circle(outer_diameter / 2).extrude(length, both=False)
# Cut the inner hole horizontally through the cylinder
result = result.faces("<X").workplane(centerOption="CenterOfMass").circle(inner_diameter / 2).cutThruAll()
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")