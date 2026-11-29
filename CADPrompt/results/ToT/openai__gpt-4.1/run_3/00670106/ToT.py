import cadquery as cq

# Create a short cylinder oriented along the X-axis
diameter = 1.5
height = 0.440903
result = (
    cq.Workplane("XY")
    .circle(diameter / 2)
    .extrude(height)
    .rotate((0,0,0), (0,1,0), 90)
)

result.val().exportStl("ToT.stl")