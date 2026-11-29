import cadquery as cq

length = 0.668421
width = 0.334211
height = 0.668421
cutout_dia = 0.2625

# First extrude the rectangle into a solid, then cut the circular cutout
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
    .faces('>Z')
    .workplane()
    .center(0, 0)
    .circle(cutout_dia / 2)
    .cutThruAll()
)

result.val().exportStl('CoV.stl')