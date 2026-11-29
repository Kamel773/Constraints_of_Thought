import cadquery as cq

# Create two circles with the same center but different radii and extrude the difference
result = (
    cq.Workplane('XY')
    .center(0.260308, 0)
    .circle(0.489821)
    .circle(0.319623)
    .extrude(0.006808)
)
result.val().exportStl('CoV.stl')