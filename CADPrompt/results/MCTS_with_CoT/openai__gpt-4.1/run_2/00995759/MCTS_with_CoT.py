import cadquery as cq
length = 0.75
width = 0.5
height = 0.375
diameter = 0.5357
radius = diameter / 2
base = cq.Workplane('XY').rect(length, width).extrude(height)
face_center_y = width / 2
semi_circle_center_x = 0
semi_circle_center_y = face_center_y
semi_circle_center_z = height / 2
semi_circle_sketch = (
    cq.Workplane('YZ')
    .workplane(origin=(length/2, 0, height/2))
    .moveTo(0, -radius)
    .radiusArc((0, radius), radius)
    .close()
)
cutout = base.cut(semi_circle_sketch.extrude(-width))
cutout.val().exportStl("MCTS_with_CoT.stl")