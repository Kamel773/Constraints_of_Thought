import cadquery as cq
result = cq.Workplane("XY").rect(0.982759, 0.124138)
# Check if there are faces to select before calling faces()
if result.faces().size() > 0:
    result = result.faces("<Y").rect(0.444828, 0.124138).cutThruAll()
    result = result.faces(">Y").rect(0.444828, 0.124138).cutThruAll()
result = result.extrude(0.827586)
result = result.translate((0, -0.062069, 0.077586))
result.val().exportStl("CoV.stl")