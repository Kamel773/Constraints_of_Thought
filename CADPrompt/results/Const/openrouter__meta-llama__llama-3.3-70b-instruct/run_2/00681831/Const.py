from cadquery import cq

diameter = 0.955953
radius = diameter / 2
base_length = 0.163062
top_length = base_length
height = diameter - 0.698688
width = 0.295686

# Draw a circle with the specified diameter
circle = cq.Workplane('XY').circle(radius).val()

# Cut out a small isosceles trapezium from the top of the circle
trapezium = (
    cq.Workplane('XY')
    .rect(base_length, height, centered=True)
    .vertices()
    .fillet(0.05)
)

sketch = circle.cut(trapezium)

cylinder = sketch.extrude(width)

cylinder = cylinder.translate((0, width/2, -0.272116))

cylinder.val().exportStl("Const.stl")