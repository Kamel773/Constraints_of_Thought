import cadquery as cq
result = cq.Workplane().rect(1.5, 16304).extrude(1.22283).faces('+Z').hole(0.130435 / 2, 0.433378, 0.008152)
result = result.faces('+Z').hole(0.130435 / 2, 0.433378, 0.008152 + 0.195652)
result = result.faces('+Z').hole(0.130435 / 2, 0.433378, 0.008152+ 2 * 0.195652)
result.val().exportStl('CTP.stl')