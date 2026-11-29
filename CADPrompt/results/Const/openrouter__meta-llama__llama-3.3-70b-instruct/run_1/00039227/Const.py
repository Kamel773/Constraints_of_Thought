from cadquery import cq

diameter = 1.27949
radius = diameter / 2
height = 1  # arbitrary height, can be adjusted as needed
rectangle_length = 0.787604
rectangle_width =0.50695

cylinder = cq.Workplane("XY").circle(radius).extrude(height)
rectangle = cq.Workplane("XY").rect(rectangle_length, rectangle_width, centered=True).extrude(height)
result = cylinder - rectangle
result.val().exportStl("Const.stl")