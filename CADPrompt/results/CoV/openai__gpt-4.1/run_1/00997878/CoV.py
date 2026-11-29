import cadquery as cq

length = 0.448905
width = 0.75
height = 0.136861
hole_len = 0.328467
hole_wid = 0.229927
hole_space = 0.104015
fillet_rad = 0.02
hole_offset = (hole_wid/2) + (hole_space/2)
centers = [(-hole_offset, 0), (hole_offset, 0)]

# Create the main box
result = (
    cq.Workplane('XY')
    .box(length, width, height)
    # Cut the holes (rectangular cuts)
    .faces('>Z').workplane()
    .pushPoints(centers)
    .rect(hole_len, hole_wid)
    .cutThruAll()
    # Fillet the box's vertical edges for rounded corners
    .edges('|Z').fillet(fillet_rad)
)

result.val().exportStl('CoV.stl')