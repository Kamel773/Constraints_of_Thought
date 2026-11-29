import cadquery as cq

cq.Workplane = cq.Workplane
result = cq.Workplane("XY").box(1.5,1.2, 0.147638)
result = result.faces("+Z").workplane().box(0.975, 0.675, 0.11811, combine=False)
result = result.cut(result.faces("+Z").workplane().box(0.975, 0.675, 0.11811, combine=True))
result = result.faces("+Z").workplane().box(1.25274, 0.982742, 0.041339, combine=True)
small_box1 = result.faces("+Z").workplane(centerOption = 'Projected').box(0.059055, 0.11811, 0.088583, combine=False).translate((0.390573, 0.314204, 0))
small_box2 = result.faces("+Z").workplane(centerOption = 'Projected').box(0.059055, 0.11811, 0.088583, combine=False).translate((-0.390573, 0.314204, 0))
result = result.union(small_box1)
result = result.union(small_box2)
result = result.translate((0, 0,-0.073819))
result.val().exportStl("CoV.stl")