import cadquery as cq

base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2

base = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)
upper_y_offset = -(base_width/2) + (upper_width/2)
upper = base.faces('>Z').workplane(centerOption="CenterOfMass").transformed(offset=(0, upper_y_offset, 0)).rect(upper_length, upper_width).extrude(upper_height)
result = upper
result = result.faces('>Z').workplane(centerOption="CenterOfMass").transformed(offset=(0, 0, -upper_height)).hole(hole_diameter, base_height + upper_height)
bbox = result.val().BoundingBox()
x_center = (bbox.xmax + bbox.xmin)/2
y_center = (bbox.ymax + bbox.ymin)/2
z_center = (bbox.zmax + bbox.zmin)/2
result = result.translate((-x_center, -y_center, -z_center))
result.val().exportStl("MCTS_with_CoT.stl")