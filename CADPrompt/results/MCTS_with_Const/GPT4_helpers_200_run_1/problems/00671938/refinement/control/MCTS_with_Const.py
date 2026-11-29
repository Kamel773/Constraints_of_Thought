import cadquery as cq
height = 0.75
diameter = 0.419231
radius = diameter / 2.0
center1 = (-0.09259, -0.022198)
center2 = (0.082574, 0.01872)
wp = cq.Workplane("XY")
sketch = (wp.moveTo(center1[0], center1[1])
            .circle(radius)
            .moveTo(center2[0]-center1[0], center2[1]-center1[1])
            .circle(radius))
result = sketch.extrude(height)
result.val().exportStl("MCTS_with_Const.stl")
