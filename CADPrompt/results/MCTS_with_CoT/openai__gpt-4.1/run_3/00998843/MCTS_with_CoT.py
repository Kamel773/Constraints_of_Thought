import cadquery as cq

base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2

upper_center_y = -(base_width/2) + (upper_width/2)

result = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)
result = result.faces('>Z').workplane(centerOption='CenterOfMass').transformed(offset=(0, upper_center_y, 0))
result = result.rect(upper_length, upper_width).extrude(upper_height)
hole_depth = base_height + upper_height
hole_center_z = base_height + (upper_height/2)
# Select the top face of the upper block only, which is guaranteed co-planar
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_diameter, depth=hole_depth, clean=True)
bbox = result.val().BoundingBox()
x_center = (bbox.xmin + bbox.xmax)/2
y_center = (bbox.ymin + bbox.ymax)/2
z_center = (bbox.zmin + bbox.zmax)/2
result = result.translate((-x_center, -y_center, -z_center))
result.val().exportStl('MCTS_with_CoT.stl')