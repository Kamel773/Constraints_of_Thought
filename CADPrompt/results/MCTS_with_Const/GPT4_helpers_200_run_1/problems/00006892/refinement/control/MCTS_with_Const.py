import cadquery as cq

length = 1.5
width = 0.52105
height = 0.15789
semi_diameter = 1.701232
semi_radius = semi_diameter / 2

# Create the base rectangular prism
result = cq.Workplane('XY').box(length, width, height)

# The semi-circle cutout is to be positioned so that it cuts through the center of one of the longer faces (the wide face, i.e., the length x height face)
# Place the semi-circle on the side face (length x height), centered along length, and centered vertically in height, at the positive Y face (width/2)

cut_sketch = (
    cq.Workplane('YZ')
    .workplane(origin=(length/2, width/2, 0))
    .center(0, 0)
    .moveTo(-semi_radius, 0)
    .lineTo(semi_radius, 0)
    .threePointArc((0, semi_radius), (-semi_radius, 0))
    .close()
)

cut = cut_sketch.extrude(-width)

result = result.cut(cut)

result.val().exportStl("MCTS_with_Const.stl")
